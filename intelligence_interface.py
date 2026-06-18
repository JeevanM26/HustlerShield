import logging
from typing import Dict, Any, List
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# -------------------------------------------------------------------------
# NO-COMPROMISE CONFIGURATION: Strict Logging & Application Setup
# -------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger("IntelligenceService")

app = FastAPI(
    title="HustlerShield - Intelligence Interface",
    description="Production-grade ML & Graph inference service for Bank of India PS-2.",
    version="1.0.0",
)

# -------------------------------------------------------------------------
# NO-COMPROMISE API CONTRACTS: Strict Input Validation (Pydantic)
# If another service sends bad data, it is rejected immediately.
# -------------------------------------------------------------------------
class TransactionInput(BaseModel):
    """
    Strict schema for incoming transactions. 
    Every field is validated. If the core system sends a negative amount, 
    the request is automatically rejected with a 422 Unprocessable Entity.
    """
    transaction_id: str = Field(..., description="Unique ID for the transaction")
    account_number: str = Field(..., description="The account initiating the transaction")
    beneficiary_account: str = Field(..., description="The account receiving the transaction")
    amount: float = Field(..., gt=0, description="Transaction amount (must be strictly greater than 0)")
    transaction_type: str = Field(..., description="E.g., RTGS, NEFT, IMPS")
    is_international: bool = Field(False, description="Flag for international transactions")
    
    # 18 Key Features from Hackathon Problem Statement 2 can be added here
    # Example:
    velocity_24h: int = Field(default=0, ge=0, description="Number of transactions in the last 24h")
    
    class Config:
        json_schema_extra = {
            "example": {
                "transaction_id": "TXN_998273645",
                "account_number": "ACC_1001",
                "beneficiary_account": "ACC_2002",
                "amount": 50000.0,
                "transaction_type": "IMPS",
                "is_international": False,
                "velocity_24h": 5
            }
        }

class InferenceResponse(BaseModel):
    """
    Strict schema for the response sent back to the Core System.
    """
    transaction_id: str
    ml_confidence_score: float = Field(..., ge=0.0, le=1.0, description="LightGBM Probability of being a Mule (0.0 to 1.0)")
    is_mule_flag: bool = Field(..., description="Hard flag based on threshold")
    graph_risk_score: int = Field(..., ge=0, le=100, description="Neo4j connectivity risk score (0 to 100)")
    shap_explanations: Dict[str, float] = Field(..., description="Top features contributing to the decision")

# -------------------------------------------------------------------------
# NO-COMPROMISE ROUTES
# -------------------------------------------------------------------------

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """Liveness probe for Docker/Kubernetes routing."""
    return {"status": "healthy", "service": "Intelligence Interface"}

@app.post("/analyze_transaction", response_model=InferenceResponse, status_code=status.HTTP_200_OK)
async def analyze_transaction(payload: TransactionInput):
    """
    Primary endpoint for the ML service. 
    Accepts transaction data, runs inference (mocked for now), and returns risk scores.
    """
    try:
        logger.info(f"Received transaction {payload.transaction_id} for analysis. Amount: ₹{payload.amount}")
        
        # TODO: [Integration Point] Pass payload to LightGBM model
        # mock_ml_score = lightgbm_model.predict(payload)
        mock_ml_score = 0.85
        
        # TODO: [Integration Point] Pass accounts to Neo4j to check hops
        # mock_graph_score = neo4j_client.check_distance(payload.account_number, payload.beneficiary_account)
        mock_graph_score = 75
        
        # TODO: [Integration Point] Extract SHAP values
        mock_shap = {"velocity_24h": 0.45, "amount": 0.30}

        # Determine hard flag
        is_mule = mock_ml_score > 0.80

        response = InferenceResponse(
            transaction_id=payload.transaction_id,
            ml_confidence_score=mock_ml_score,
            is_mule_flag=is_mule,
            graph_risk_score=mock_graph_score,
            shap_explanations=mock_shap
        )
        
        logger.info(f"Analysis complete for {payload.transaction_id}. Flagged as Mule: {is_mule}")
        return response

    except Exception as e:
        logger.error(f"Critical failure during inference: {str(e)}")
        # Never leak internal server errors to the client; catch and return a safe 500
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal inference engine failure."
        )

# -------------------------------------------------------------------------
# RUNNER (For local testing without Uvicorn CLI)
# -------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    logger.info("Starting Intelligence Service in STANDALONE mode...")
    uvicorn.run(app, host="0.0.0.0", port=8001)
