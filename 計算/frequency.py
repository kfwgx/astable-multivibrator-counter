"""用元件值計算無穩態電路的週期與頻率，並和示波器讀值比較。

執行：python frequency.py（只用 Python 標準函式庫）
"""
R3 = 47e3      # Q1 基極電阻
R16 = 1e3      # 和可變電阻串聯的固定電阻
R15_MAX = 100e3  # 可變電阻最大值
C2 = 10e-6     # 和 R3 搭配
C3 = 47e-6     # 和 R15 + R16 搭配

MEASURED_PERIOD = 0.3549  # 示波器自動量測的週期（最短週期的畫面），秒


def timing(r15, r16=R16, c2=C2, c3=C3):
    t1 = 0.693 * R3 * c2             # Q1 截止的時間
    t2 = 0.693 * (r15 + r16) * c3    # Q2 截止的時間
    return t1, t2, t1 + t2


def show(name, values):
    t1, t2, t = values
    print(f"{name}: T1={t1:.4f} s  T2={t2:.4f} s  T={t:.4f} s  f={1 / t:.3f} Hz")


if __name__ == "__main__":
    shortest = timing(0)
    show("可變電阻 0 ohm   ", shortest)
    show("可變電阻 100 kohm", timing(R15_MAX))
    diff = (MEASURED_PERIOD - shortest[2]) / shortest[2] * 100
    print(f"實測最短週期 {MEASURED_PERIOD:.4f} s，和計算值相差 {diff:+.1f}%")
    print("--- 若改用原電路圖標示的 1 uF 與 R16 = 220 ohm ---")
    show("可變電阻 0 ohm   ", timing(0, 220, 1e-6, 1e-6))
    show("可變電阻 100 kohm", timing(R15_MAX, 220, 1e-6, 1e-6))
