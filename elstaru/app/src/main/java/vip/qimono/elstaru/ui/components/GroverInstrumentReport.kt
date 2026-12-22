package vip.qimono.elstaru.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.dp
import vip.qimono.elstaru.model.GroverExperimentState

@Composable
fun GroverInstrumentReport(
    state: GroverExperimentState,
    onMarkAnotherState: () -> Unit,
    onInspectCircuit: () -> Unit,
    modifier: Modifier = Modifier
) {
    Column(
        modifier = modifier
            .fillMaxWidth()
            .background(Color(0xFF1E222B), RoundedCornerShape(12.dp))
            .border(2.dp, Color(0xFF2C313C), RoundedCornerShape(12.dp))
            .padding(16.dp)
    ) {
        Text(
            text = "GROVER REPORT",
            fontFamily = FontFamily.Monospace,
            color = Color(0xFFABB2BF),
            style = MaterialTheme.typography.labelMedium
        )
        Spacer(modifier = Modifier.height(8.dp))
        
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .background(Color(0xFF14161D), RoundedCornerShape(8.dp))
                .padding(12.dp)
        ) {
            Column {
                Text("GROVER SEARCH       n=3", fontFamily = FontFamily.Monospace, color = Color(0xFF61AFEF))
                Text("N=2^n=8             k=${state.iterations}", fontFamily = FontFamily.Monospace, color = Color(0xFF61AFEF))
                Spacer(modifier = Modifier.height(4.dp))
                Text("Of|x> = (-1)^f(x)|x>", fontFamily = FontFamily.Monospace, color = Color(0xFFE5C07B))
                Text("G = D*Of", fontFamily = FontFamily.Monospace, color = Color(0xFFE5C07B))
                Text("G^2|s> -> |011>", fontFamily = FontFamily.Monospace, color = Color(0xFFE5C07B))
                Spacer(modifier = Modifier.height(4.dp))
                Text("P(${state.markedState}) = 0.9453", fontFamily = FontFamily.Monospace, color = Color(0xFF98C379))
                Text("ANS [${state.markedState}]", fontFamily = FontFamily.Monospace, color = Color(0xFFE06C75))
            }
        }
        
        Spacer(modifier = Modifier.height(16.dp))
        
        Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(
                onClick = onMarkAnotherState,
                modifier = Modifier.weight(1f).border(1.dp, Color.White.copy(alpha = 0.2f), RoundedCornerShape(8.dp)),
                colors = ButtonDefaults.buttonColors(containerColor = Color.White.copy(alpha = 0.05f))
            ) {
                Text("Mark another state")
            }
            Button(
                onClick = onInspectCircuit,
                modifier = Modifier.weight(1f).border(1.dp, Color.White.copy(alpha = 0.2f), RoundedCornerShape(8.dp)),
                colors = ButtonDefaults.buttonColors(containerColor = Color.White.copy(alpha = 0.05f))
            ) {
                Text("Inspect circuit")
            }
        }
    }
}
