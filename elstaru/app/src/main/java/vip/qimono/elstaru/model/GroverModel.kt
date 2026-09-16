package vip.qimono.elstaru.model

data class GroverProbability(
    val state: String,
    val probability: Float,
    val isMarked: Boolean
)

data class GroverExperimentState(
    val markedState: String = "011",
    val iterations: Int = 2,
    val probabilities: List<GroverProbability> = emptyList(),
    val selectedReportPage: String = "GROVER REPORT"
)
