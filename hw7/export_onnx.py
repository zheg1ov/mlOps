"""Export MobileNetV2 to ONNX and compare outputs on a synthetic input."""

from pathlib import Path

import numpy as np
import onnx
import onnxruntime as ort
import torch
from torchvision.models import MobileNet_V2_Weights, mobilenet_v2


def main() -> None:
    """Export a pretrained network and verify numerical agreement."""
    output = Path("models/mobilenet_v2.onnx")
    output.parent.mkdir(exist_ok=True)
    model = mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT).eval()
    sample = torch.rand(1, 3, 224, 224)
    torch.onnx.export(
        model,
        sample,
        output,
        input_names=["image"],
        output_names=["logits"],
        dynamic_axes={"image": {0: "batch"}, "logits": {0: "batch"}},
        opset_version=17,
    )
    onnx.checker.check_model(onnx.load(output))
    expected = model(sample).detach().numpy()
    actual = ort.InferenceSession(str(output), providers=["CPUExecutionProvider"]).run(
        None, {"image": sample.numpy()}
    )[0]
    np.testing.assert_allclose(actual, expected, rtol=1e-3, atol=1e-5)
    print(f"exported and verified {output}")


if __name__ == "__main__":
    main()
