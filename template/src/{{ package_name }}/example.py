"""An example module. Replace it with your own code."""

from collections.abc import Sequence

from compas.geometry import Point
from compas.geometry import centroid_points
from compas.typing import PointLike


def centroid(points: Sequence[PointLike]) -> Point:
    """Compute the centroid of a set of points.

    Parameters
    ----------
    points
        The points, as COMPAS points or XYZ coordinates.

    Returns
    -------
    Point
        The centroid of the points.

    Examples
    --------
    >>> centroid([[0, 0, 0], [2, 0, 0], [2, 2, 0], [0, 2, 0]])
    Point(x=1.0, y=1.0, z=0.0)

    """
    x, y, z = centroid_points(points)
    return Point(x, y, z)
