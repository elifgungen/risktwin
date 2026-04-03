"""
RiskTwin - Hakkında / Yol Haritası Sayfası
Projenin amacı, hedef kullanıcı, mimari ve gelişim planı.
"""
import streamlit as st
from components.metric_cards import render_disclaimer, render_summary_grid, render_phase_card


def render_about():
    st.markdown("""
    <div class="page-hero">
        <div class="page-kicker">Strategy & Context</div>
        <h1 class="page-title">Hakkında</h1>
        <p class="page-summary">
            Proje vizyonu, hedef kullanıcı, mimari kararlar ve gelişim planı.
        </p>
        <div class="page-tags">
            <span class="page-tag">Karar desteği</span>
            <span class="page-tag">Açıklanabilir risk</span>
            <span class="page-tag">Yol haritası</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    render_summary_grid([
        {"eyebrow": "Bağlam Etiketi", "chip": "SİSMİK_GÜVENLİK", "chip_variant": "blue", "caption": ""},
        {"eyebrow": "Karar Katmanı", "chip": "KURUMSAL_KARAR", "chip_variant": "green", "caption": ""},
        {"eyebrow": "Teknik Yöntem", "chip": "ML_TABANLI", "chip_variant": "amber", "caption": ""},
        {"eyebrow": "Olgunluk Seviyesi", "value": "TRL-8", "value_size": "var(--rt-text-lg)", "caption": "Heuristic-first ürün çekirdeği"},
    ])

    # ═══════════════════════════════════════
    # PROJE AMACI
    # ═══════════════════════════════════════
    st.markdown('<div class="section-header">PROJE AMACI</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="rt-card">
        <p style="color:var(--rt-text); font-size:0.95rem; line-height:1.8;">
            <strong style="color:var(--rt-text);">RiskTwin</strong>, bina veya parsel verisini deprem tehlikesi, temel yapı/proje
            parametreleri ve coğrafi katmanlarla birleştirerek deprem risk taraması, proje uygunluk kıyası ve
            inceleme/güçlendirme önceliği üreten <strong style="color:var(--rt-blue);">AI destekli bir karar destek dijital twini</strong> MVP'sidir.
        </p>
        <p style="color:var(--rt-text); font-size:0.95rem; line-height:1.8;">
            Amacımız mühendislik kararını vermek değil, <strong style="color:var(--rt-amber);">doğru soruların doğru zamanda
            sorulmasını sağlamak</strong> ve karar vericileri veri odaklı biçimde bilgilendirmektir.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════
    # HEDEF KULLANICI
    # ═══════════════════════════════════════
    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">HEDEF KULLANICI</div>', unsafe_allow_html=True)

    u1, u2, u3, u4 = st.columns(4)
    users = [
        ("BLD", "Belediyeler", "Risk değerlendirme birimleri, kentsel dönüşüm müdürlükleri"),
        ("YD", "Yapı Denetim", "İnşaat denetim firmaları, proje kontrol ekipleri"),
        ("GD", "Geliştiriciler", "Kentsel dönüşüm projecileri, büyük inşaat firmaları"),
        ("AF", "AFAD / İl Öİ", "Afet yönetimi karar vericileri, il özel idareleri"),
    ]
    for col, (icon, title, desc) in zip([u1, u2, u3, u4], users):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-badge">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-desc">{desc}</div>
            </div>""", unsafe_allow_html=True)

    # ═══════════════════════════════════════
    # KULLANIM SENARYOLARI
    # ═══════════════════════════════════════
    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">KULLANIM SENARYOLARI</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="rt-card">
        <div class="rt-scenario-item">
            <div class="rt-scenario-item__title">Senaryo 1: Belediye Toplu Risk Taraması</div>
            <div class="rt-scenario-item__text">
                Bir ilçede öncelikli inceleme gerektiren binaları hızla belirlemek.
                RiskTwin ile tüm binaları parametre bazlı tarayarak yüksek risk grubundakileri listeleyin.
            </div>
        </div>
        <div class="rt-scenario-item">
            <div class="rt-scenario-item__title">Senaryo 2: Yeni Proje Ön Değerlendirme</div>
            <div class="rt-scenario-item__text">
                Yeni bir konut projesi için lokasyon ve yapı parametrelerini girerek proje uygunluğunu kontrol etmek.
                Alternatif kat sayısı ve sistem senaryolarını karşılaştırmak.
            </div>
        </div>
        <div class="rt-scenario-item">
            <div class="rt-scenario-item__title">Senaryo 3: Güçlendirme Önceliklendirme</div>
            <div class="rt-scenario-item__text">
                Mevcut yapı stoku içinde güçlendirme bütçesinin en etkili şekilde kullanılacağı binaları belirlemek.
                Güçlendirme senaryosunun risk düşürme potansiyelini görmek.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════
    # MİMARİ
    # ═══════════════════════════════════════
    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">TEKNİK MİMARİ</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="rt-card">
        <div class="architecture-panel">
            <div class="architecture-row">
                <div class="architecture-label">Kullanıcı katmanı</div>
                <div class="architecture-text">Streamlit dashboard, Folium harita ve Plotly görselleştirmeleri ile karar ekranları tek yerde toplanır.</div>
            </div>
            <div class="architecture-row">
                <div class="architecture-label">İş mantığı</div>
                <div class="architecture-text">Scoring engine, scenario engine ve explainability modülleri riski hesaplar, kıyaslar ve Türkçe açıklamaya çevirir.</div>
            </div>
            <div class="architecture-row">
                <div class="architecture-label">ML hazırlığı</div>
                <div class="architecture-text">Feature engineering, eğitim ve predict katmanı heuristic yaklaşımı veri büyüdükçe supervised modele evriltecek şekilde hazırdır. Mevcut olgunluk seviyesi ürün mantığı için TRL-8 olarak konumlanır.</div>
            </div>
            <div class="architecture-row">
                <div class="architecture-label">Veri katmanı</div>
                <div class="architecture-text">AFAD, OSM, TÜİK ve kullanıcı girdileri aynı karar akışına beslenerek lokasyon ve yapı düzeyinde birlikte değerlendirilir.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════
    # NEDEN HEURİSTİC + ML HİBRİT?
    # ═══════════════════════════════════════
    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">NEDEN HEURİSTİC + ML HİBRİT?</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="rt-card">
        <div class="rt-grid-2" style="gap:var(--rt-space-lg);">
            <div>
                <div class="rt-feature-highlight">Heuristic Avantajları</div>
                <ul style="color:var(--rt-muted); font-size:var(--rt-text-base); line-height:1.8; margin:0; padding-left:1.2rem;">
                    <li>Etiketli veri gerektirmez</li>
                    <li>Kurallar doğrudan açıklanabilir</li>
                    <li>Uzmanlar doğrulayabilir ve ayarlayabilir</li>
                    <li>Hemen çalışır, eğitim beklemez</li>
                </ul>
            </div>
            <div>
                <div class="rt-accent-text--blue" style="font-weight:600; margin-bottom:var(--rt-space-sm);">ML Avantajları</div>
                <ul style="color:var(--rt-muted); font-size:var(--rt-text-base); line-height:1.8; margin:0; padding-left:1.2rem;">
                    <li>Veriden öğrenerek hassasiyet artışı</li>
                    <li>Non-linear ilişkileri yakalayabilir</li>
                    <li>Veri büyüdükçe performans artar</li>
                    <li>SHAP ile model açıklanabilirliği</li>
                </ul>
            </div>
        </div>
        <div class="rt-card__footer" style="color:var(--rt-text);">
            <strong style="color:var(--rt-text);">Strateji:</strong> Heuristic ile başla, veri toplandıkça ML'e geç.
            Her iki katman paralel çalışır; ML modeli heuristic'ten daha iyi performans gösterene kadar
            heuristic birincil motor olarak kalır.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════
    # SINIRLILIKLAR
    # ═══════════════════════════════════════
    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">TEKNİK SINIRLILIKLAR</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="rt-card">
        <ul style="color:var(--rt-text); font-size:var(--rt-text-base); line-height:1.8; margin:0; padding-left:1.2rem;">
            <li>MVP aşamasında <strong style="color:var(--rt-amber);">heuristic skorlama</strong> kullanılmaktadır</li>
            <li>Veri seti <strong style="color:var(--rt-amber);">demo/sentetik veriye</strong> dayanmaktadır</li>
            <li>Zemin verisi <strong style="color:var(--rt-amber);">kullanıcı girdisi</strong> olarak alınmaktadır</li>
            <li>Tek şehir (<strong style="color:var(--rt-amber);">İstanbul</strong>) için kurulmuştur</li>
            <li>AFAD otomatik entegrasyonu henüz <strong style="color:var(--rt-amber);">aktif değildir</strong></li>
            <li>Kesin statik proje üretmez, kolon/donatı boyutlandırmaz</li>
            <li>Resmi tahliye kararı vermez, mühendislik onayı yerine geçmez</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # ═══════════════════════════════════════
    # GELİŞİM PLANI
    # ═══════════════════════════════════════
    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">GELİŞİM PLANI</div>', unsafe_allow_html=True)

    render_phase_card(
        "FAZ 1 — TAMAMLANDI",
        "Heuristic MVP + Baseline ML",
        "Kural tabanlı skorlama, senaryo karşılaştırma, Türkçe açıklanabilir çıktı, demo veri seti, Streamlit dashboard, baseline ML pipeline, 39 test",
        variant="active",
    )
    render_phase_card(
        "FAZ 2 — SONRAKI",
        "Gerçek Veri + Supervised Model",
        "AFAD/OSM otomatik entegrasyon, çoklu şehir, hasar etiketli veri ile model eğitimi, SHAP açıklanabilirlik, PostGIS, toplu tarama",
        variant="default",
    )
    render_phase_card(
        "FAZ 3 — VİZYON",
        "Derin Entegrasyon",
        "BIM (IFC) dosya okuma, TUCBS/belediye açık veri, zemin etüdü katmanı, FastAPI backend, çok kullanıcılı erişim, CI/CD",
        variant="future",
    )

    st.markdown('<div class="rt-spacer-lg"></div>', unsafe_allow_html=True)
    render_disclaimer()
