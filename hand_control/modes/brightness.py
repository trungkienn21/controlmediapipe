import numpy as np

from .. import state
from ..config import MARGIN
from ..media_controls import sbc
from ..state import S


def che_do_do_sang(cac_moc, cac_ngon, _kich_thuoc, _thoi_diem):
    _, ngon_tro, ngon_giua, ngon_ap_ut, ngon_ut = cac_ngon
    if not (ngon_tro and not (ngon_giua or ngon_ap_ut or ngon_ut)):
        S["status"] = "Brightness: giu ngon tro"
        return
    do_sang_muc_tieu = float(np.interp(cac_moc[8][1], (MARGIN, 1 - MARGIN), (100, 0)))
    S["bright"] += (do_sang_muc_tieu - S["bright"]) * 0.3
    S["status"] = f"Brightness {int(S['bright'])}%"
    if state.brightness_worker is not None:
        state.brightness_worker.target = int(round(S["bright"] / 2) * 2)
