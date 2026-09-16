package vip.qimono.elstaru

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.material3.adaptive.currentWindowAdaptiveInfoV2
import androidx.compose.ui.Modifier
import vip.qimono.elstaru.layout.PostureDetector
import vip.qimono.elstaru.ui.debug.DebugTelemetryScreen
import vip.qimono.elstaru.ui.theme.ElstaruTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ElstaruTheme {
                val adaptiveInfo = currentWindowAdaptiveInfoV2()
                val layoutMode = PostureDetector.calculateElstaruLayoutMode(adaptiveInfo)

                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    DebugTelemetryScreen(
                        layoutMode = layoutMode,
                        adaptiveInfo = adaptiveInfo,
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}
