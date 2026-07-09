import operator

def analyze_app_market_data(app_categories_data):
    """
    Analyzes hypothetical app market data to identify potential opportunities.
    This simulates using data to make informed decisions about app ideas.
    """
    print("--- Mobil Uygulama Fikri Analizi (Simülasyon) ---")
    print("Veri Odaklı Yaklaşımla Kârlı Fikirleri Keşfetme\n")

    # Define weights for different data points in our opportunity score calculation.
    # These weights reflect the importance given to each factor in determining potential profitability.
    WEIGHTS = {
        "market_size": 0.4,
        "monetization_ease": 0.3,
        "growth_trend": 0.2,
        "competition_level": 0.1 # Competition is a negative factor, so its weight is effectively subtracted.
    }

    analyzed_opportunities = []

    for category in app_categories_data:
        # Calculate a simple 'opportunity score' based on the simulated data.
        # This score helps quantify the attractiveness of an app category,
        # directly illustrating the article's concept of using data for strategic decisions.
        # Higher scores indicate better potential for a profitable app idea.
        opportunity_score = (
            (category["market_size_score"] * WEIGHTS["market_size"]) +
            (category["monetization_ease_score"] * WEIGHTS["monetization_ease"]) +
            (category["growth_trend_score"] * WEIGHTS["growth_trend"]) -
            (category["competition_level_score"] * WEIGHTS["competition_level"]) # High competition reduces opportunity.
        )
        category["opportunity_score"] = round(opportunity_score, 2)
        analyzed_opportunities.append(category)

    # Sort categories by opportunity score in descending order to highlight the best prospects.
    analyzed_opportunities.sort(key=operator.itemgetter("opportunity_score"), reverse=True)

    print("Analiz Sonuçları (Fırsat Puanına Göre Sıralanmış):\n")
    print(f"{'Kategori':<25} {'Pazar Büyüklüğü':<15} {'Rekabet':<10} {'Para Kazanma':<15} {'Büyüme Trendi':<15} {'Fırsat Puanı':<15}")
    print("-" * 100)

    for i, category in enumerate(analyzed_opportunities):
        print(f"{category['category_name']:<25} {category['market_size_score']:<15} {category['competition_level_score']:<10} {category['monetization_ease_score']:<15} {category['growth_trend_score']:<15} {category['opportunity_score']:<15}")
        if i == 0:
            print(f"\n✨ En Yüksek Fırsat: '{category['category_name']}' - Bu kategori, simüle edilmiş verilere göre en yüksek potansiyele sahip görünüyor.\n")

    print("\n--- Veri Odaklı Karar Verme Önerisi ---")
    print("Bu simülasyon, mobil uygulama fikirleri geliştirirken pazar verilerini (boyut, rekabet, para kazanma potansiyeli, büyüme) analiz etmenin önemini göstermektedir.")
    print("Gerçek dünyada, bu tür veriler pazar araştırmaları, analitik araçlar ve trend raporları aracılığıyla toplanır.")
    print("Amacımız, popüler trendleri körü körüne takip etmek yerine, somut verilere dayanarak stratejik kararlar almaktır.")

if __name__ == "__main__":
    # Hypothetical data for various app categories (scores 1-10, higher is better/more).
    # This data simulates market research findings that would inform app idea generation.
    app_market_data = [
        {
            "category_name": "Sağlık ve Fitness",
            "market_size_score": 8,      # Büyük pazar (Large market)
            "competition_level_score": 6,  # Orta rekabet (Medium competition)
            "monetization_ease_score": 9,  # Abonelikler, premium özellikler kolay (Subscriptions, premium features easy)
            "growth_trend_score": 8      # Yüksek büyüme (High growth)
        },
        {
            "category_name": "Mobil Oyunlar",
            "market_size_score": 10,     # Çok büyük pazar (Very large market)
            "competition_level_score": 9,  # Çok yüksek rekabet (Very high competition)
            "monetization_ease_score": 7,  # Reklamlar, uygulama içi satın almalar (Ads, in-app purchases)
            "growth_trend_score": 6      # Orta büyüme (Medium growth)
        },
        {
            "category_name": "Üretkenlik Araçları",
            "market_size_score": 7,      # Orta büyüklükte pazar (Medium-sized market)
            "competition_level_score": 7,  # Yüksek rekabet (High competition)
            "monetization_ease_score": 8,  # Abonelikler, tek seferlik satın almalar (Subscriptions, one-time purchases)
            "growth_trend_score": 7      # Orta-yüksek büyüme (Medium-high growth)
        },
        {
            "category_name": "Niş Hobi Uygulamaları", # Örneğin, belirli bir koleksiyon takip uygulaması (e.g., specific collectible tracking app)
            "market_size_score": 4,      # Küçük pazar (Small market)
            "competition_level_score": 3,  # Düşük rekabet (Low competition)
            "monetization_ease_score": 6,  # Tek seferlik satın alma, premium özellikler (One-time purchase, premium features)
            "growth_trend_score": 5      # Orta büyüme (Medium growth)
        },
        {
            "category_name": "Eğitim Uygulamaları",
            "market_size_score": 7,
            "competition_level_score": 5,
            "monetization_ease_score": 7,
            "growth_trend_score": 8
        },
        {
            "category_name": "Sosyal Medya Platformları",
            "market_size_score": 9,
            "competition_level_score": 10, # Aşırı rekabet (Extreme competition)
            "monetization_ease_score": 8,
            "growth_trend_score": 6
        }
    ]

    analyze_app_market_data(app_market_data)
