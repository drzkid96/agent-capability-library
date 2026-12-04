"""Create an original, unitless drawing on a blank local grid."""
import sys
import ezdxf
from pathlib import Path

def make(path):
    doc=ezdxf.new("R2000")
    doc.units=0
    doc.header["$DIMSTYLE"]="Standard"
    m=doc.modelspace()
    m.add_line((0,0),(12,4))
    m.add_circle((8,2),1)
    m.add_arc((2,2),2,15,100)
    m.add_lwpolyline([(0,0,0.15),(6,2,-0.15),(12,4,0)],format="xyb")
    block=doc.blocks.new("SAMPLE_PIN")
    block.add_circle((0,0),0.4)
    m.add_blockref("SAMPLE_PIN",(3,2),dxfattribs={"rotation":35})
    doc.saveas(path)

if __name__=="__main__":
    make(Path(sys.argv[1]))
