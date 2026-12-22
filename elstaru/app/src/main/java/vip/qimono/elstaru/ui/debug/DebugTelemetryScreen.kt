package vip.qimono.elstaru.ui.debug

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.material3.adaptive.WindowAdaptiveInfo
import vip.qimono.elstaru.layout.ElstaruLayoutMode

@Composable
fun DebugTelemetryScreen(
    layoutMode: ElstaruLayoutMode,
    adaptiveInfo: WindowAdaptiveInfo,
    modifier: Modifier = Modifier
) {
    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(16.dp)
            .verticalScroll(rememberScrollState())
    ) {
        Text(
            text = "ELSTARU DEVICE LAB",
            style = MaterialTheme.typography.headlineMedium,
            fontWeight = FontWeight.Bold,
            color = MaterialTheme.colorScheme.primary
        )
        
        Spacer(modifier = Modifier.height(24.dp))
        
        TelemetrySection("SEMANTIC STATE")
        TelemetryItem("Layout Mode", layoutMode.name)
        
        Spacer(modifier = Modifier.height(16.dp))
        
        TelemetrySection("ADAPTIVE INFO")
        TelemetryItem("Posture Details", adaptiveInfo.windowPosture.toString())
        TelemetryItem("Is Tabletop", adaptiveInfo.windowPosture.isTabletop.toString())
        
        val windowSizeClass = adaptiveInfo.windowSizeClass
        TelemetryItem("Window Size Class", windowSizeClass.toString())
        
        Spacer(modifier = Modifier.height(16.dp))
        
        TelemetrySection("DIAGNOSTICS")
        Text("Width: ${windowSizeClass.windowWidthSizeClass}", style = MaterialTheme.typography.bodyMedium)
        Text("Height: ${windowSizeClass.windowHeightSizeClass}", style = MaterialTheme.typography.bodyMedium)
    }
}

@Composable
private fun TelemetrySection(title: String) {
    Text(
        text = title,
        style = MaterialTheme.typography.labelLarge,
        color = MaterialTheme.colorScheme.secondary,
        modifier = Modifier.padding(bottom = 8.dp)
    )
}

@Composable
private fun TelemetryItem(label: String, value: String) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 4.dp),
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Text(text = label, style = MaterialTheme.typography.bodyLarge, modifier = Modifier.weight(1f))
        Text(
            text = value,
            style = MaterialTheme.typography.bodyLarge,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.weight(2f),
            textAlign = androidx.compose.ui.text.style.TextAlign.End
        )
    }
}
