package vip.qimono.elstaru.viewmodel

import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import vip.qimono.elstaru.model.GroverExperimentState
import vip.qimono.elstaru.model.GroverProbability

class GroverViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(GroverExperimentState())
    val uiState: StateFlow<GroverExperimentState> = _uiState.asStateFlow()

    init {
        generateProbabilities(_uiState.value.markedState)
    }

    fun updateMarkedState(newState: String) {
        _uiState.update { currentState ->
            currentState.copy(markedState = newState)
        }
        generateProbabilities(newState)
    }

    fun selectReportPage(page: String) {
        _uiState.update { currentState ->
            currentState.copy(selectedReportPage = page)
        }
    }

    fun incrementIterations() {
        _uiState.update { currentState ->
            currentState.copy(iterations = (currentState.iterations + 1).coerceAtMost(5))
        }
    }

    fun decrementIterations() {
        _uiState.update { currentState ->
            currentState.copy(iterations = (currentState.iterations - 1).coerceAtLeast(0))
        }
    }

    private fun generateProbabilities(marked: String) {
        val states = listOf("000", "001", "010", "011", "100", "101", "110", "111")
        val groverProbabilities = states.map { state ->
            if (state == marked) {
                GroverProbability(state = state, probability = 121f / 128f, isMarked = true)
            } else {
                GroverProbability(state = state, probability = 1f / 128f, isMarked = false)
            }
        }
        _uiState.update { currentState ->
            currentState.copy(probabilities = groverProbabilities)
        }
    }
}
