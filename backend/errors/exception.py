class NexaPulseException(Exception):
    """
    Base exception for NexaPulse AI.
    """

    def __init__(
        self,
        message: str,
        error_code: str,
        status_code: int = 500
    ):
        self.message = message
        self.error_code = error_code
        self.status_code = status_code

        super().__init__(message)


# ============================================================
# CUSTOMER ERRORS
# ============================================================

class CustomerNotFoundError(NexaPulseException):

    def __init__(self):
        super().__init__(
            message="Customer not found",
            error_code="CUSTOMER_NOT_FOUND",
            status_code=404
        )


class CustomerDataError(NexaPulseException):

    def __init__(self):
        super().__init__(
            message="Customer data could not be processed",
            error_code="CUSTOMER_DATA_ERROR",
            status_code=500
        )


# ============================================================
# DATABASE ERRORS
# ============================================================

class DatabaseOperationError(NexaPulseException):

    def __init__(self):
        super().__init__(
            message="Database operation failed",
            error_code="DATABASE_ERROR",
            status_code=500
        )


# ============================================================
# ANALYTICS ERRORS
# ============================================================

class AnalyticsError(NexaPulseException):

    def __init__(
        self,
        message="Analytics processing failed"
    ):
        super().__init__(
            message=message,
            error_code="ANALYTICS_ERROR",
            status_code=500
        )


# ============================================================
# ML ERRORS
# ============================================================

class ModelNotFoundError(NexaPulseException):

    def __init__(self):
        super().__init__(
            message="Machine learning model was not found",
            error_code="MODEL_NOT_FOUND",
            status_code=500
        )


class ModelPredictionError(NexaPulseException):

    def __init__(
        self,
        message="Machine learning prediction failed"
    ):
        super().__init__(
            message=message,
            error_code="MODEL_PREDICTION_ERROR",
            status_code=500
        )


class ModelTrainingError(NexaPulseException):

    def __init__(
        self,
        message="Machine learning model training failed"
    ):
        super().__init__(
            message=message,
            error_code="MODEL_TRAINING_ERROR",
            status_code=500
        )


# ============================================================
# AI ERRORS
# ============================================================

class AIServiceError(NexaPulseException):

    def __init__(
        self,
        message="AI service is currently unavailable"
    ):
        super().__init__(
            message=message,
            error_code="AI_SERVICE_ERROR",
            status_code=502
        )


class AIRequestError(NexaPulseException):

    def __init__(
        self,
        message="Invalid AI request"
    ):
        super().__init__(
            message=message,
            error_code="AI_REQUEST_ERROR",
            status_code=400
        )


# ============================================================
# DASHBOARD ERRORS
# ============================================================

class DashboardGenerationError(NexaPulseException):

    def __init__(self):
        super().__init__(
            message="Dashboard generation failed",
            error_code="DASHBOARD_GENERATION_ERROR",
            status_code=500
        )


class DashboardModificationError(NexaPulseException):

    def __init__(self):
        super().__init__(
            message="Dashboard modification failed",
            error_code="DASHBOARD_MODIFICATION_ERROR",
            status_code=500
        )


# ============================================================
# FORECASTING
# ============================================================

class ForecastingError(NexaPulseException):

    def __init__(
        self,
        message="Sales forecasting failed"
    ):
        super().__init__(
            message=message,
            error_code="FORECASTING_ERROR",
            status_code=500
        )


# ============================================================
# SEGMENTATION
# ============================================================

class SegmentationError(NexaPulseException):

    def __init__(
        self,
        message="Customer segmentation failed"
    ):
        super().__init__(
            message=message,
            error_code="SEGMENTATION_ERROR",
            status_code=500
        )


# ============================================================
# SENTIMENT
# ============================================================

class SentimentAnalysisError(NexaPulseException):

    def __init__(
        self,
        message="Sentiment analysis failed"
    ):
        super().__init__(
            message=message,
            error_code="SENTIMENT_ANALYSIS_ERROR",
            status_code=500
        )


# ============================================================
# RECOMMENDATIONS
# ============================================================

class RecommendationError(NexaPulseException):

    def __init__(
        self,
        message="Business recommendation generation failed"
    ):
        super().__init__(
            message=message,
            error_code="RECOMMENDATION_ERROR",
            status_code=500
        )


# ============================================================
# SIMULATOR
# ============================================================

class SimulationError(NexaPulseException):

    def __init__(
        self,
        message="AI decision simulation failed"
    ):
        super().__init__(
            message=message,
            error_code="SIMULATION_ERROR",
            status_code=500
        )


# ============================================================
# MODEL MONITORING
# ============================================================

class ModelMonitoringError(NexaPulseException):

    def __init__(
        self,
        message="ML model monitoring failed"
    ):
        super().__init__(
            message=message,
            error_code="MODEL_MONITORING_ERROR",
            status_code=500
        )