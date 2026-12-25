package com.elyedali.daftarustadh.ui

import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.elyedali.daftarustadh.R
import com.elyedali.daftarustadh.auth.DsAuth
import com.google.android.gms.auth.api.signin.GoogleSignIn
import com.google.android.gms.common.api.ApiException
import com.google.firebase.auth.FirebaseUser
import kotlinx.coroutines.launch

/** صفحة الدخول بحساب Google (أول فتح للتطبيق). */
@Composable
fun LoginScreen(onSignedIn: (FirebaseUser) -> Unit, onLanguage: (String) -> Unit = {}) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var busy by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<String?>(null) }
    val failMsg = stringResource(R.string.login_failed)
    val launcher = rememberLauncherForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        try {
            val account = GoogleSignIn.getSignedInAccountFromIntent(result.data).getResult(ApiException::class.java)
            val token = account.idToken ?: throw IllegalStateException("no token")
            scope.launch {
                try {
                    val u = DsAuth.signInWithIdToken(token)
                    busy = false
                    if (u != null) onSignedIn(u) else error = failMsg
                } catch (e: Exception) { busy = false; error = failMsg + "\n" + (e.message ?: "") }
            }
        } catch (e: Exception) {
            busy = false
            error = failMsg + if (e is ApiException) " (${e.statusCode})" else ""
        }
    }
    // قابلة للتمرير: مع خط كبير أو شاشة صغيرة لا يختفي زر الدخول، وتبقى في وسط الشاشة إذا اتسعت
    Surface(Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.background) { androidx.compose.foundation.layout.BoxWithConstraints(Modifier.fillMaxSize()) {
        val screenH = maxHeight
        Column(Modifier.fillMaxWidth().verticalScroll(androidx.compose.foundation.rememberScrollState())
            .heightIn(min = screenH).padding(28.dp), horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(16.dp, Alignment.CenterVertically)) {
            // لغة الواجهة: العربية أو الفرنسية (بلا أعلام دول)
            val isFr = androidx.compose.ui.platform.LocalConfiguration.current.locales[0].language == "fr"
            androidx.compose.foundation.layout.Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                androidx.compose.material3.FilterChip(selected = !isFr, onClick = { if (isFr) onLanguage("ar") },
                    label = { Text("العربية", fontWeight = FontWeight.Bold, fontSize = 15.sp) })
                androidx.compose.material3.FilterChip(selected = isFr, onClick = { if (!isFr) onLanguage("fr") },
                    label = { Text("Français", fontWeight = FontWeight.Bold, fontSize = 15.sp) })
            }
            Image(painterResource(R.drawable.img_mauritania_seal), null, Modifier.size(110.dp))
            Text(stringResource(R.string.app_name), fontSize = 26.sp, fontWeight = FontWeight.Black, color = MaterialTheme.colorScheme.primary)
            stringResource(R.string.login_subtitle).takeIf { it.isNotBlank() }?.let {
                Text(it, fontSize = 17.sp, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center, color = MaterialTheme.colorScheme.onSurface)
            }
            Text(stringResource(R.string.login_hint), textAlign = TextAlign.Center, color = MaterialTheme.colorScheme.onSurfaceVariant)
            if (busy) CircularProgressIndicator()
            else Button(onClick = {
                error = null; busy = true
                launcher.launch(DsAuth.googleClient(context).signInIntent)
            }, modifier = Modifier.fillMaxWidth().height(54.dp), shape = RoundedCornerShape(14.dp)) {
                Text("G  " + stringResource(R.string.login_google), fontWeight = FontWeight.Bold, fontSize = 16.sp)
            }
            error?.let { Text(it, color = MaterialTheme.colorScheme.error, textAlign = TextAlign.Center, fontSize = 13.sp) }
            Text(stringResource(R.string.drawer_footer), fontSize = 11.sp, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    } }
}
