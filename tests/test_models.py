from sentinelai.models.pipeline import MultilingualInferencePipeline


def test_pipeline_components_exist() -> None:
    pipeline = MultilingualInferencePipeline()
    assert pipeline.language_detector is not None
    assert pipeline.sentiment_model is not None
    assert pipeline.emotion_model is not None
