"""Project a WGS84 lon/lat into a stated projected CRS; optional pyproj dependency."""
import argparse
import math
from pyproj import CRS, Transformer
from pyproj.exceptions import ProjError


def project(lon, lat, target):
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("expected longitude then latitude in degrees")
    crs=CRS.from_user_input(target)
    if not crs.is_projected:
        raise ValueError("choose a projected target CRS")
    area=crs.area_of_use
    if area is None:
        raise ValueError("target has no published area of use; choose a documented CRS")
    west,south,east,north=area.bounds
    inside_lon=(west<=lon<=east) if west<=east else (lon>=west or lon<=east)
    if not inside_lon or not south<=lat<=north:
        raise ValueError("coordinates fall outside the target CRS area of use")
    transform=Transformer.from_crs("EPSG:4326",crs,always_xy=True,allow_ballpark=False)
    x,y=transform.transform(lon,lat,errcheck=True)
    if not all(map(math.isfinite,(x,y))):
        raise ValueError("projection failed")
    return x,y,crs.axis_info[0].unit_name


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("longitude",type=float)
    p.add_argument("latitude",type=float)
    p.add_argument("target_crs")
    a=p.parse_args()
    try:
        print(*project(a.longitude,a.latitude,a.target_crs))
    except (ValueError,ProjError) as exc:
        p.error(str(exc))
