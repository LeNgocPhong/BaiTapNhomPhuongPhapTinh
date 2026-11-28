import math
from typing import Callable, Dict, List, Any

def newton_raphson(
    f: Callable[[float], float],
    df: Callable[[float], float],
    x0: float,
    tol: float = 1e-8,
    max_iter: int = 100,
    deriv_tol: float = 1e-12,
    div_tol: float = 1e10
) -> Dict[str, Any]:
    """
    Giải phương trình f(x) = 0 bằng phương pháp Newton-Raphson.
    Trả về dictionary chứa trạng thái, nghiệm, số vòng lặp và lịch sử chi tiết.
    """
    xn = float(x0)
    history: List[Dict[str, float]] = []

    for step in range(1, max_iter + 1):
        fx = f(xn)
        dfx = df(xn)

        # Kiểm tra đạo hàm bằng 0 hoặc quá gần 0
        if abs(dfx) < deriv_tol:
            history.append({
                "iter": step,
                "x_n": xn,
                "f_xn": fx,
                "df_xn": dfx,
                "step_size": float("nan")
            })
            return {
                "x0": x0,
                "root": None,
                "iterations": step - 1,
                "status": "zero_derivative",
                "history": history
            }

        step_size = abs(fx / dfx)
        x_next = xn - fx / dfx
        fx_next = f(x_next)

        history.append({
            "iter": step,
            "x_n": xn,
            "f_xn": fx,
            "df_xn": dfx,
            "step_size": step_size,
            "x_next": x_next,
            "f_xnext": fx_next
        })

        # Kiểm tra tràn số / phân kỳ ra vô cực
        if math.isnan(x_next) or math.isinf(x_next) or abs(x_next) > div_tol:
            return {
                "x0": x0,
                "root": None,
                "iterations": step,
                "status": "diverged",
                "history": history
            }

        # Điều kiện hội tụ kép bắt buộc theo quy định nhóm
        if abs(x_next - xn) < tol and abs(fx_next) < tol:
            return {
                "x0": x0,
                "root": x_next,
                "iterations": step,
                "status": "converged",
                "history": history
            }

        xn = x_next

    return {
        "x0": x0,
        "root": xn,
        "iterations": max_iter,
        "status": "max_iter_reached",
        "history": history
    }