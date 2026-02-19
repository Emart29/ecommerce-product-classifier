import pytest
from pathlib import Path
import torch
from src.api.main import predict_text, model, tokenizer

@pytest.mark.skipif(model is None, reason="Model not loaded")
def test_predict_text_output_format():
    text = "Apple iPhone 14 Pro"
    category, confidence, label, proc_time = predict_text(text)
    
    assert isinstance(category, str)
    assert isinstance(confidence, float)
    assert 0 <= confidence <= 1.0
    assert isinstance(label, int)
    assert isinstance(proc_time, float)
    assert proc_time > 0

@pytest.mark.skipif(model is None, reason="Model not loaded")
def test_predict_text_empty():
    with pytest.raises(Exception):
        predict_text("")

@pytest.mark.skipif(model is None, reason="Model not loaded")
def test_predict_consistency():
    text = "Nike shoes for basketball"
    res1 = predict_text(text)
    res2 = predict_text(text)
    
    # Category and label should be identical for same input
    assert res1[0] == res2[0]
    assert res1[2] == res2[2]
