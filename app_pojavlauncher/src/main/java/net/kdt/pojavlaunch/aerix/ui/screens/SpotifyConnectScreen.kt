package net.kdt.pojavlaunch.aerix.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.sp
import net.kdt.pojavlaunch.aerix.components.GlassPanel
import net.kdt.pojavlaunch.aerix.theme.AerixSpacing
import net.kdt.pojavlaunch.aerix.theme.AerixSurface

@Composable
fun SpotifyConnectScreen() {
    AerixPage(
        title = "Spotify Connect",
        subtitle = "FN LAUNCHER"
    ) {
        Column(
            modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(AerixSpacing.md)
        ) {
            GlassPanel(modifier = Modifier.fillMaxWidth()) {
                Text(
                    text = "Connect your Spotify account",
                    color = AerixSurface.textPrimary,
                    fontSize = 14.sp
                )
                Text(
                    text = "Spotify account linking is not configured yet. FN LAUNCHER needs its own Spotify Developer app and secure sign-in redirect before the Connect button can be enabled.",
                    color = AerixSurface.textSecondary,
                    fontSize = 12.sp
                )
                Text(
                    text = "Never enter your Spotify password into FN LAUNCHER. Sign-in should happen on Spotify's official authorization page.",
                    color = AerixSurface.textMuted,
                    fontSize = 11.sp
                )
            }
        }
    }
}
