package vip.qimono.elstaru.layout

import androidx.compose.material3.adaptive.WindowAdaptiveInfo
import androidx.window.core.layout.WindowSizeClass

object PostureDetector {
    fun calculateElstaruLayoutMode(adaptiveInfo: WindowAdaptiveInfo): ElstaruLayoutMode {
        val windowSizeClass = adaptiveInfo.windowSizeClass
        val isCompactWidth = !windowSizeClass.isWidthAtLeastBreakpoint(WindowSizeClass.WIDTH_DP_MEDIUM_LOWER_BOUND)

        return when {
            adaptiveInfo.windowPosture.isTabletop -> ElstaruLayoutMode.TABLETOP
            isCompactWidth -> ElstaruLayoutMode.COMPACT
            else -> ElstaruLayoutMode.FULLY_OPEN
        }
    }
}
