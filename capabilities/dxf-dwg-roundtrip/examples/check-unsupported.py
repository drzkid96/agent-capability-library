"""Generate a DXF with a spline to exercise the review-required route."""
import sys
import ezdxf
doc=ezdxf.new("R2000")
doc.units=0
doc.header["$DIMSTYLE"]="Standard"
doc.modelspace().add_spline([(0,0),(2,1),(4,0),(8,3)])
doc.saveas(sys.argv[1])

