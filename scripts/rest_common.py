import os, sys
sys.path.insert(0, '/home/claude/nitro-guide/scripts')
sys.path.insert(0, '/home/claude/out')
import batch3_overrides as B
import batch4_overrides as B4   # 三格 FRAME
V = B.V
V.FRAME.setdefault('四格並排', '四格並排（2×2），四格同一光線、同一距離，中間細白分隔線，格子上下都沒有標題列或字幕條。')
CABIN = '白天的車內，駕駛座視角'
PASS = '白天的車內，副駕駛座視角'
REAR = '白天，後車門打開，站在車門外往車內看後座（停在騎樓陰影下）'
DOOR = '白天，副駕駛座車門打開，站在車門外往車內看副駕駛座（停在騎樓陰影下）'
DRVDOOR = '白天，駕駛座車門打開，站在車門外往車內看駕駛座（停在騎樓陰影下）'
SHADE = B.SHADE                      # 車頭前方車外
OUT = B.OUT                          # 騎樓旁車外
SIDE = '有遮蔭的路邊車位，白天，站在車身側邊從車外拍（不在車內）'
WHEELV = '有遮蔭的路邊車位，白天，蹲在車輪旁從車外拍（不在車內）'
REARV = '有遮蔭的路邊車位，白天，站在車尾後方從車外拍（不在車內）'
STREET = '白天，站在車外拍（不在車內）'
SPRAY = B.SPRAY_CLOTH
FAB = '淺灰色布面座椅'
WHEEL_S = '黑色皮革方向盤（中央沒有廠徽）'
