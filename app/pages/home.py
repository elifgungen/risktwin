"""
RiskTwin - Ana Sayfa / Proje Tanıtımı
Yarışma showcase sayfası: Hero, Problem, Çözüm, Nasıl Çalışır, Veri Kaynakları, Yol Haritası.
"""
import streamlit as st
from components.metric_cards import (
    render_feature_card,
    render_step_card,
    render_disclaimer,
    render_summary_grid,
    render_phase_card,
)


def render_home():
    # ═══════════════════════════════════════════
    # HERO BÖLÜMÜ
    # ═══════════════════════════════════════════
    st.markdown("""
    <div class="hero-section">
        <div class="hero-main">
            <div class="hero-kicker">Risk Intelligence Command</div>
            <div class="hero-title">RiskTwin</div>
            <div class="hero-subtitle">
                Deprem riski, proje uygunluğu ve inceleme önceliğini tek karar yüzeyinde birleştiren açıklanabilir risk motoru.
            </div>
            <div class="hero-meta-grid">
                <div class="hero-meta-card">
                    <div class="hero-meta-value">05</div>
                    <div class="hero-meta-label">Aktif lokasyon seti</div>
                </div>
                <div class="hero-meta-card">
                    <div class="hero-meta-value">36</div>
                    <div class="hero-meta-label">Demo bina girdisi</div>
                </div>
                <div class="hero-meta-card">
                    <div class="hero-meta-value">04</div>
                    <div class="hero-meta-label">Senaryo aksiyonu</div>
                </div>
                <div class="hero-meta-card">
                    <div class="hero-meta-value">TR</div>
                    <div class="hero-meta-label">Açıklanabilir çıktı dili</div>
                </div>
            </div>
        </div>
        <div class="hero-side">
            <div class="hero-side-card hero-side-card--signal">
                <div class="hero-side-label">Canlı Operasyon Özeti</div>
                <div class="hero-side-value">Risk taraması için okunabilir komuta yüzeyi</div>
                <div class="hero-side-desc">
                    Amaç güzel görünen bir demo değil; belediye, geliştirici ve teknik ekip için aynı veriyi aynı cümlelerle okutmak.
                </div>
                <div class="hero-signal-list">
                    <div class="hero-signal-item">
                        <div class="hero-signal-item__label">Karar Ailesi</div>
                        <div class="hero-signal-item__value">Risk + Uygunluk + Öncelik</div>
                    </div>
                    <div class="hero-signal-item">
                        <div class="hero-signal-item__label">Arayüz Tonu</div>
                        <div class="hero-signal-item__value">Kurumsal, teknik, izlenebilir</div>
                    </div>
                    <div class="hero-signal-item">
                        <div class="hero-signal-item__label">Çekirdek Mod</div>
                        <div class="hero-signal-item__value">Heuristic-first, ML-ready</div>
                    </div>
                </div>
            </div>
            <div class="hero-side-card hero-side-card--command">
                <div class="hero-side-label">Bu Ekranda Ne Farklı?</div>
                <div class="hero-side-desc">
                    Ürün mesajı artık kart kümeleri, editorial bloklar ve sinyal panelleriyle sunuluyor.
                    Tek tek widget değil, daha net bir ürün kabuğu hissi hedefleniyor.
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="rt-spacer-md"></div>', unsafe_allow_html=True)

    st.markdown(
        """
        <div class="editorial-grid">
            <div class="editorial-card editorial-card--accent">
                <div class="summary-eyebrow">Ürün Vaadi</div>
                <h3 class="editorial-title">Parçalı saha verisini tek karar yüzeyinde toplamak.</h3>
                <p class="editorial-text">
                    RiskTwin bir dashboard koleksiyonu değil. Belediyenin risk taraması, geliştiricinin proje ön analizi
                    ve teknik ekibin inceleme önceliği aynı yüzeyde aynı veri ailesiyle okunur.
                </p>
            </div>
            <div class="editorial-card">
                <div class="summary-eyebrow">Neden Şimdi?</div>
                <div class="editorial-list">
                    <div class="editorial-item">
                        <div class="editorial-item__code">ER</div>
                        <div>
                            <div class="editorial-item__title">Erken tarama zorunlu hale geldi</div>
                            <div class="editorial-item__desc">Riski sahada geç fark etmek artık operasyonel olarak pahalı.</div>
                        </div>
                    </div>
                    <div class="editorial-item">
                        <div class="editorial-item__code">KD</div>
                        <div>
                            <div class="editorial-item__title">Karar bütçeleri daha görünür olmalı</div>
                            <div class="editorial-item__desc">İnceleme, güçlendirme ve dönüşüm sıralaması veriyle savunulabilmeli.</div>
                        </div>
                    </div>
                    <div class="editorial-item">
                        <div class="editorial-item__code">UX</div>
                        <div>
                            <div class="editorial-item__title">Hedef sadece mockup değil</div>
                            <div class="editorial-item__desc">Streamlit içinde ürünleşebilir ve okunabilir bir kabuk tasarlanıyor.</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # PROBLEM BÖLÜMÜ
    # ═══════════════════════════════════════════
    st.markdown('<div class="section-header">PROBLEM</div>', unsafe_allow_html=True)

    pc1, pc2 = st.columns([2, 1])
    with pc1:
        st.markdown("""
        <div class="rt-card">
            <h3 style="color:var(--rt-text); margin-top:0;">Parçalı Değerlendirme, Geç Kalan Kararlar</h3>
            <p style="color:var(--rt-text); line-height:1.7; font-size:0.95rem;">
            Türkiye'de bina ve proje kararları çoğu zaman deprem tehlikesi, yapı özellikleri ve mekânsal veriler
            arasında <strong style="color:var(--rt-amber);">parçalı biçimde</strong> değerlendiriliyor.
            Bu durum riskin geç fark edilmesine, yanlış önceliklendirmeye ve yavaş karar süreçlerine yol açıyor.
            </p>
            <p style="color:var(--rt-text); line-height:1.7; font-size:0.95rem;">
            Mevcut süreçler <strong style="color:var(--rt-red);">uzman bağımlı, zaman alıcı ve yüksek maliyetli</strong>.
            Milyonlarca yapının ön değerlendirmesi ölçeklenebilir bir yaklaşım gerektiriyor.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with pc2:
        st.markdown("""
        <div class="rt-card" style="text-align:center; padding:var(--rt-space-xl) var(--rt-space-md);">
            <div style="font-size:2.5rem; font-weight:800; color:var(--rt-red);">6.7M+</div>
            <div class="summary-caption" style="margin-top:var(--rt-space-xs);">
                Türkiye'de deprem riski altında<br/>tahmini yapı sayısı
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # ÇÖZÜM BÖLÜMÜ
    # ═══════════════════════════════════════════
    st.markdown('<div class="section-header">ÇÖZÜM</div>', unsafe_allow_html=True)

    sol1, sol2, sol3 = st.columns(3)
    with sol1:
        render_feature_card(
            "RT", "Deprem Risk Taraması",
            "Bina ve lokasyon parametrelerini deprem tehlikesi verileriyle birleştirerek hızlı ve açıklanabilir risk skoru üretir."
        )
    with sol2:
        render_feature_card(
            "PQ", "Proje Uygunluk Kıyası",
            "Mevcut veya planlanan yapıların deprem bölgesine uygunluğunu değerlendirir ve proje uygunluk skoru hesaplar."
        )
    with sol3:
        render_feature_card(
            "IO", "İnceleme Önceliği",
            "Risk seviyesine göre detaylı inceleme ve güçlendirme önceliği belirler, karar vericilere yol haritası sunar."
        )

    st.markdown(
        """
        <div class="rt-card rt-card--compact" style="margin-top:var(--rt-space-md);">
            <div class="summary-eyebrow">Çözüm Çerçevesi</div>
            <div class="summary-caption">
                RiskTwin tek bir skor üreten araç değil; lokasyon, yapı durumu ve müdahale alternatiflerini
                aynı karar ailesine bağlayan kurumsal bir ön değerlendirme katmanıdır.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # NASIL ÇALIŞIR?
    # ═══════════════════════════════════════════
    st.markdown('<div class="section-header">NASIL ÇALIŞIR?</div>', unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        render_step_card(1, "Konum Seç", "Haritadan veya listeden deprem bölgesindeki lokasyonu seç.")
    with s2:
        render_step_card(2, "Parametreleri Gir", "Bina yaşı, kat sayısı, taşıyıcı sistem ve zemin sınıfını belirle.")
    with s3:
        render_step_card(3, "Skoru Al", "Deprem risk skoru, proje uygunluk ve inceleme önceliğini gör.")
    with s4:
        render_step_card(4, "Senaryoları Kıyasla", "Güçlendirme, kat azaltma gibi alternatiflerin etkisini karşılaştır.")

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # VERİ KAYNAKLARI
    # ═══════════════════════════════════════════
    st.markdown('<div class="section-header">VERİ KAYNAKLARI</div>', unsafe_allow_html=True)

    d1, d2, d3, d4 = st.columns(4)
    with d1:
        render_feature_card(
            "AF", "AFAD",
            "Deprem tehlike verisi. Lokasyon bazlı hazard input olarak kullanılır."
        )
    with d2:
        render_feature_card(
            "OS", "OSM / Geofabrik",
            "Bina footprint, yol ağı, POI ve mahalle sınırı katmanları."
        )
    with d3:
        render_feature_card(
            "KG", "Kullanıcı Girdisi",
            "Bina yaşı, kat sayısı, taşıyıcı sistem, zemin sınıfı ve güçlendirme durumu."
        )
    with d4:
        render_feature_card(
            "TC", "TÜİK / TUCBS",
            "Nüfus yoğunluğu bağlam verisi ve coğrafi referans katmanları (opsiyonel)."
        )

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # ÜRÜN ÖZELLİKLERİ
    # ═══════════════════════════════════════════
    st.markdown('<div class="section-header">ÜRÜN ÖZELLİKLERİ</div>', unsafe_allow_html=True)

    f1, f2 = st.columns(2)
    with f1:
        st.markdown("""
        <div class="rt-card">
            <div class="rt-feature-highlight">Açıklanabilir Skor</div>
            <div class="rt-feature-highlight__desc">Her skor kararı Türkçe doğal dil ile açıklanır. Hangi faktörler riski artırıyor, neden bu öncelik verildi?</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="rt-card">
            <div class="rt-feature-highlight">Harita Destekli Analiz</div>
            <div class="rt-feature-highlight__desc">Folium tabanlı interaktif harita ile lokasyon bazlı risk görselleştirmesi ve mahalle sınırları.</div>
        </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
        <div class="rt-card">
            <div class="rt-feature-highlight">Senaryo Karşılaştırma</div>
            <div class="rt-feature-highlight__desc">Güçlendirme, kat azaltma, zemin iyileştirme senaryolarının risk üzerindeki etkisini yan yana görün.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="rt-card">
            <div class="rt-feature-highlight">ML-Ready Mimari</div>
            <div class="rt-feature-highlight__desc">Heuristic baseline + eğitilebilir ML pipeline. Veri toplandıkça supervised modele geçiş hazır.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # YOL HARİTASI
    # ═══════════════════════════════════════════
    st.markdown('<div class="section-header">YOL HARİTASI</div>', unsafe_allow_html=True)

    render_phase_card(
        "FAZ 1 — ŞU AN",
        "Heuristic MVP + Baseline ML",
        "Kural tabanlı skorlama, senaryo karşılaştırma, açıklanabilir çıktı, demo veri seti, Streamlit dashboard",
        variant="active",
    )
    render_phase_card(
        "FAZ 2 — YAKIN GELECEK",
        "Gerçek Veri + Supervised Model",
        "AFAD/OSM otomatik entegrasyon, çoklu şehir, hasar etiketli veri ile model eğitimi, SHAP açıklanabilirlik",
        variant="default",
    )
    render_phase_card(
        "FAZ 3 — VİZYON",
        "Derin Entegrasyon + BIM",
        "TUCBS/belediye açık veri, BIM dosya okuma, zemin etüdü katmanı, API layer, çok kullanıcılı erişim",
        variant="future",
    )

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)

    # ═══════════════════════════════════════════
    # DISCLAIMER
    # ═══════════════════════════════════════════
    render_disclaimer()
