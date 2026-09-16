package vip.qimono.elstaru

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.material3.adaptive.currentWindowAdaptiveInfoV2
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import vip.qimono.elstaru.layout.ElstaruLayoutMode
import vip.qimono.elstaru.layout.PostureDetector
import vip.qimono.elstaru.ui.layouts.CompactElstaruLayout
import vip.qimono.elstaru.ui.layouts.FullyOpenElstaruLayout
import vip.qimono.elstaru.ui.layouts.TabletopElstaruLayout
import vip.qimono.elstaru.viewmodel.GroverViewModel
import vip.qimono.elstaru.ui.theme.ElstaruTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ElstaruTheme {
                val adaptiveInfo = currentWindowAdaptiveInfoV2()
                val layoutMode = PostureDetector.calculateElstaruLayoutMode(adaptiveInfo)
                
                val groverViewModel: GroverViewModel = viewModel()
                val groverState by groverViewModel.uiState.collectAsState()

                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    val modifier = Modifier.padding(innerPadding)
                    when (layoutMode) {
                        ElstaruLayoutMode.COMPACT -> CompactElstaruLayout(state = groverState, modifier = modifier)
                        ElstaruLayoutMode.FULLY_OPEN -> FullyOpenElstaruLayout(state = groverState, modifier = modifier)
                        ElstaruLayoutMode.TABLETOP -> TabletopElstaruLayout(state = groverState, modifier = modifier)
                    }
                }
            }
        }
    }
}
