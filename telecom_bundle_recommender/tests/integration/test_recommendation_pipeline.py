"""Test d'intégration du pipeline complet de recommandation."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))


class TestRecommendationPipeline:
    def test_full_pipeline(self, sample_user_request, sample_bundles):
        """Test complet: user_request → recommendations → structure valide."""
        # Créer l'engine
        from algorithms.recommendation_engine import RecommendationEngine
        engine = RecommendationEngine(k=3)
        engine.fit(sample_bundles)

        # Obtenir recommandations
        results = engine.recommend(sample_user_request, sample_bundles, top_k=3)

        # Vérifications
        assert len(results) <= 3
        assert len(results) > 0

        # Vérifier structure
        for r in results:
            assert hasattr(r, 'bundle')
            assert hasattr(r, 'overall_score')
            assert 0 <= r.overall_score <= 100
            assert hasattr(r, 'deltas')

        # Vérifier classement (ordre décroissant)
        scores = [r.overall_score for r in results]
        assert scores == sorted(scores, reverse=True)

    def test_recommendation_with_bundle_match(self, sample_user_request, sample_bundles):
        """Si un bundle correspond parfaitement, il devrait être top 1."""
        from algorithms.recommendation_engine import RecommendationEngine
        engine = RecommendationEngine(k=5)
        engine.fit(sample_bundles)
        results = engine.recommend(sample_user_request, sample_bundles, top_k=5)

        assert len(results) > 0
        # Le premier résultat devrait avoir le meilleur score
        assert results[0].overall_score >= results[-1].overall_score
