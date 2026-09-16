package vip.qimono.elstaru.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.unit.dp
import vip.qimono.elstaru.model.GroverProbability

// Qimono Gold for marked state
val QimonoGold = Color(0xFFFFD700)
val QimonoViolet = Color(0xFF8A2BE2)

@Composable
fun CompactProbabilityBars(
    probabilities: List<GroverProbability>,
    modifier: Modifier = Modifier
) {
    Column(modifier = modifier.fillMaxWidth().height(250.dp)) {
        Text("BILDIGO probability-distribution", style = MaterialTheme.typography.labelLarge)
        Canvas(modifier = Modifier.fillMaxSize().padding(top = 16.dp)) {
            val barWidth = size.width / (probabilities.size * 1.5f)
            val spacing = (size.width - (barWidth * probabilities.size)) / (probabilities.size + 1)
            
            probabilities.forEachIndexed { index, prob ->
                val barHeight = size.height * prob.probability
                val x = spacing + index * (barWidth + spacing)
                val y = size.height - barHeight
                
                drawRoundRect(
                    color = if (prob.isMarked) QimonoGold else QimonoViolet,
                    topLeft = Offset(x, y),
                    size = Size(barWidth, barHeight),
                    cornerRadius = CornerRadius(4.dp.toPx())
                )
            }
        }
    }
}

@Composable
fun FlatProbabilityHeatmap(
    probabilities: List<GroverProbability>,
    modifier: Modifier = Modifier
) {
    Column(modifier = modifier.fillMaxWidth().aspectRatio(1f)) {
        Text("BILDIGO probability heatmap", style = MaterialTheme.typography.labelLarge)
        Spacer(modifier = Modifier.height(16.dp))
        Column(modifier = Modifier.fillMaxSize()) {
            val chunked = probabilities.chunked(4)
            chunked.forEach { row ->
                Row(modifier = Modifier.weight(1f).fillMaxWidth()) {
                    row.forEach { prob ->
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                                .padding(2.dp)
                                .background(
                                    if (prob.isMarked) QimonoGold.copy(alpha = prob.probability.coerceIn(0.2f, 1f))
                                    else QimonoViolet.copy(alpha = prob.probability.coerceIn(0.1f, 1f))
                                ),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = prob.state,
                                style = MaterialTheme.typography.labelSmall,
                                color = Color.White
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun TabletopExtrudedVisualization(
    probabilities: List<GroverProbability>,
    modifier: Modifier = Modifier
) {
    // Hybrid visualization: height + color intensity
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
         Canvas(modifier = Modifier.fillMaxSize()) {
            val itemWidth = size.width / 4.5f
            val itemHeight = size.height / 2.5f
            val spacing = 10.dp.toPx()
            
            probabilities.forEachIndexed { index, prob ->
                val row = index / 4
                val col = index % 4
                
                val x = col * (itemWidth + spacing) + spacing
                val y = row * (itemHeight + spacing) + spacing
                
                // Extrusion simulation using offset and size
                val extrusion = prob.probability * 50.dp.toPx()
                
                // Base
                drawRect(
                    color = (if (prob.isMarked) QimonoGold else QimonoViolet).copy(alpha = 0.3f),
                    topLeft = Offset(x, y),
                    size = Size(itemWidth, itemHeight)
                )
                
                // Extruded Top
                drawRect(
                    color = if (prob.isMarked) QimonoGold else QimonoViolet,
                    topLeft = Offset(x, y - extrusion),
                    size = Size(itemWidth, itemHeight),
                )
            }
        }
    }
}
