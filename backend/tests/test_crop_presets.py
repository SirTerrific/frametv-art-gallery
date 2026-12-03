"""Covers the crop presets offered for a Frame TV panel.

Run with: pytest tests/test_crop_presets.py
"""

import pytest
from PIL import Image as PILImage

from utils.crop_image import CROP_PRESETS, CropImageError, get_preset_crop_box


@pytest.fixture
def image(tmp_path):
    def make(width, height):
        path = tmp_path / f"{width}x{height}.png"
        PILImage.new("RGB", (width, height), "red").save(path)
        return str(path)
    return make


def test_the_frame_tv_panel_size_is_offered_as_a_preset():
    assert CROP_PRESETS["3840x2160"]["width"] == 3840
    assert CROP_PRESETS["3840x2160"]["height"] == 2160


def test_the_4k_preset_takes_a_centred_panel_sized_crop(image):
    x, y, width, height = get_preset_crop_box(image(4200, 2400), "3840x2160")

    assert (width, height) == (3840, 2160), "exactly the panel, no rescaling on the TV"
    assert x == (4200 - 3840) // 2 and y == (2400 - 2160) // 2, "centred"


def test_a_source_smaller_than_the_panel_is_not_asked_for_more_than_it_has(image):
    x, y, width, height = get_preset_crop_box(image(1600, 900), "3840x2160")

    assert (x, y) == (0, 0)
    assert (width, height) == (1600, 900), "the whole image, not a box past its edge"


def test_an_unknown_preset_is_refused(image):
    with pytest.raises(CropImageError):
        get_preset_crop_box(image(4200, 2400), "not-a-preset")


def test_a_crop_refreshes_the_hash_and_keeps_the_tv_copies():
    """New digest for the new pixels; the TV records stay so the old copy can still be removed."""
    import io
    import os

    import app as backend

    backend.app.config["TESTING"] = True
    client = backend.app.test_client()
    with backend.app.app_context():
        backend.db.drop_all()
        backend.db.create_all()
    buf = io.BytesIO()
    PILImage.new("RGB", (60, 40), "red").save(buf, format="PNG")
    buf.seek(0)
    client.post("/api/upload", data={"file": (buf, "cropme.png")}, content_type="multipart/form-data")
    with backend.app.app_context():
        image = backend.Image.query.filter_by(filename="cropme.png").one()
        old_digest = image.sha256
        tv = backend.TV(ip="192.0.2.80", token="1")
        backend.db.session.add(tv)
        backend.db.session.commit()
        backend.db.session.add(backend.UploadedImage(image_id=image.id, tv_id=tv.id, content_id="MY_F0002"))
        backend.db.session.commit()

    res = client.post("/api/images/cropme.png/crop", json={"x": 0, "y": 0, "width": 30, "height": 20})
    assert res.status_code == 200, res.get_json()

    folder = backend.app.config["UPLOAD_FOLDER"]
    try:
        with PILImage.open(os.path.join(folder, "cropme.png")) as cropped:
            assert cropped.size == (30, 20)
        assert not [n for n in os.listdir(folder) if n.endswith(".tmp")], "no staging file left"
        with backend.app.app_context():
            image = backend.Image.query.filter_by(filename="cropme.png").one()
            assert image.sha256 and image.sha256 != old_digest
            record = backend.UploadedImage.query.one()
            assert record.content_id == "MY_F0002", "the uncropped copy on the TV is still tracked"
    finally:
        os.remove(os.path.join(folder, "cropme.png"))
