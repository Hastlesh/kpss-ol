package com.celikgames.kpssol

import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.window.ComposeUIViewController
import platform.Foundation.NSProcessInfo

/** iOS uygulamasının giriş noktası (iosApp/Sources/KpssOlApp.swift). kopru: Swift'teki iPhone kütüphaneleri köprüsü. */
fun MainViewController(kopru: IosKopru?) = ComposeUIViewController {
    IosAyar.kopru = kopru
    val kapsam = rememberCoroutineScope()
    val durum = remember {
        gosterimHazirla()
        UygulamaDurum(kapsam).also { d ->
            when (ortam("KPSS_EKRAN")) {
                "dersler" -> d.sekme = Sekme.Dersler
                "kartlar" -> d.sekme = Sekme.Kartlar
                "profil" -> d.sekme = Sekme.Profil
                "karsilama" -> d.git(Ekran.Karsilama)
            }
        }
    }
    App(durum)
}

/**
 * Gösterim modu — YALNIZ simülatör testinde (CI: SIMCTL_CHILD_* ortam değişkenleri). Normal açılışta bu değişkenler yoktur.
 *  KPSS_ORNEK=1 → örnek ilerleme (ekran görüntüleri dolu görünsün) · KPSS_TEMA=koyu · KPSS_EKRAN=dersler|kartlar|profil|karsilama
 */
private fun ortam(ad: String): String? = NSProcessInfo.processInfo.environment[ad] as? String

private fun gosterimHazirla() {
    if (ortam("KPSS_ORNEK") != "1") return
    val b = Oyun.bugun()
    val gunler = (0..6).associate { (b - it) to GunKaydi(soru = listOf(34, 41, 28, 30, 52, 18, 37)[it], dogru = listOf(27, 33, 20, 25, 44, 13, 30)[it], oz = 3, kt = 12) }
    val il = Ilerleme(
        karsilamaGoruldu = true, ad = "Elif", sinavTuru = "lisans", sinavGunu = b + 214, gunlukHedef = 30,
        xp = 2840, seri = 23, enUzunSeri = 23, sonGun = b, dondurucu = 2, gunler = gunler,
        toplamDogru = 812, toplamYanlis = 214, kusursuzTest = 4,
        rozetler = setOf("ilk", "s100", "s500", "seri3", "seri7", "kusursuz", "deneme1", "ozet", "tarih"),
        yildiz = mapOf("tar-islam-oncesi" to 3, "tar-osm-kurulus" to 2, "cog-iklim" to 3, "vat-temel" to 1),
        denemeler = listOf(DenemeKaydi(simdiMs() - 86_400_000L, 30, 22, 5, 1980)),
        tema = ortam("KPSS_TEMA") ?: "",
    )
    Depo.yaz("ilerleme", JSON.encodeToString(Ilerleme.serializer(), il))
}
