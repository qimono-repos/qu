package vip.qimono.elstaru.ui.layouts

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import vip.qimono.elstaru.model.GroverExperimentState
import vip.qimono.elstaru.ui.components.*

@Composable
fun CompactElstaruLayout(
    state: GroverExperimentState,
    modifier: Modifier = Modifier
) {
    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(16.dp)
            .verticalScroll(rememberScrollState()),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        ElstaruHeader()
        CompactProbabilityBars(probabilities = state.probabilities)
        GroverInstrumentReport(state = state, onMarkAnotherState = {}, onInspectCircuit = {})
    }
}

@Composable
fun FullyOpenElstaruLayout(
    state: GroverExperimentState,
    modifier: Modifier = Modifier
) {
    Row(
        modifier = modifier
            .fillMaxSize()
            .padding(16.dp),
        horizontalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Column(modifier = Modifier.weight(1f)) {
            ElstaruHeader()
            Spacer(modifier = Modifier.height(16.dp))
            GroverInstrumentReport(state = state, onMarkAnotherState = {}, onInspectCircuit = {})
        }
        Column(modifier = Modifier.weight(1f)) {
            FlatProbabilityHeatmap(probabilities = state.probabilities)
        }
    }
}

@Composable
fun TabletopElstaruLayout(
    state: GroverExperimentState,
    modifier: Modifier = Modifier
) {
    Column(modifier = modifier.fillMaxSize()) {
        // Upper half (Observation)
        Column(
            modifier = Modifier
                .weight(1f)
                .fillMaxWidth()
                .padding(16.dp)
        ) {
            ElstaruHeader()
            Box(modifier = Modifier.weight(1f).fillMaxWidth()) {
                TabletopExtrudedVisualization(probabilities = state.probabilities)
            }
        }
        
        // Lower half (Analysis & Control)
        Column(
            modifier = Modifier
                .weight(1f)
                .fillMaxWidth()
                .padding(16.dp),
            verticalArrangement = Arrangement.Center
        ) {
            GroverInstrumentReport(state = state, onMarkAnotherState = {}, onInspectCircuit = {})
        }
    }
}
