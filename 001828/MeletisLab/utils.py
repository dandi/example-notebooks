import h5py
import remfile
from dandi.dandiapi import DandiAPIClient
from pynwb import NWBHDF5IO

DANDISET_ID = "001828"
DANDISET_VERSION = "0.261203.1528"


def get_asset(session_id: str):
    """Return the DANDI asset matching session_id (needed for video widgets)."""
    with DandiAPIClient() as client:
        dandiset = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        return next(
            a for a in dandiset.get_assets()
            if session_id in a.path and a.path.endswith(".nwb")
        )


def stream_nwb(session_id: str):
    """Stream an NWB file from DANDI by matching session_id against asset paths."""
    asset = get_asset(session_id)
    s3_url = asset.get_content_url(follow_redirects=1, strip_query=True)
    rf = remfile.File(s3_url)
    f = h5py.File(rf, mode="r")
    io = NWBHDF5IO(file=f)
    return io.read()
