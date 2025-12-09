"""Simple rule-based AI-like palm reading demo."""
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class PalmFeatures:
    """Key palm descriptors used for generating a reading."""

    lifeline_depth: str  # e.g. "deep", "medium", "shallow"
    headline_curve: str  # e.g. "straight", "slight", "curved"
    heartline_shape: str  # e.g. "long", "short", "split"
    mount_strength: str  # e.g. "jupiter", "saturn", "venus", "balanced"
    dominant_hand: str  # e.g. "left" or "right"


def _score_lifeline(depth: str) -> Dict[str, str]:
    depth_map = {
        "deep": ("体力充沛，抗压好", "适合高强度任务或创业节奏"),
        "medium": ("精力平衡，懂得自我调节", "适合稳健推进、计划型目标"),
        "shallow": ("需要刻意保养和休息", "适合合作分工，避免过度消耗"),
    }
    return {
        "energy": depth_map.get(depth, ("精力特点未知", "保持规律作息"))[0],
        "suggestion": depth_map.get(depth, ("精力特点未知", "保持规律作息"))[1],
    }


def _score_headline(curve: str) -> Dict[str, str]:
    curve_map = {
        "straight": ("逻辑清晰、决策理性", "用数据与步骤表支撑行动"),
        "slight": ("兼顾理性与创造", "适合产品、设计或策略工作"),
        "curved": ("想象力强、共情力高", "创意或内容表达是优势"),
    }
    return {
        "mind": curve_map.get(curve, ("思维特征多样", "记录想法，定期复盘"))[0],
        "suggestion": curve_map.get(curve, ("思维特征多样", "记录想法，定期复盘"))[1],
    }


def _score_heartline(shape: str) -> Dict[str, str]:
    shape_map = {
        "long": ("情感投入且稳重", "注重长期关系的维护"),
        "short": ("情感表达直接", "及时表达需求，减少误会"),
        "split": ("情感层面易摇摆", "做决定前给自己冷静时间"),
    }
    return {
        "relationship": shape_map.get(shape, ("情感模式多样", "用开放沟通减少猜测"))[0],
        "suggestion": shape_map.get(shape, ("情感模式多样", "用开放沟通减少猜测"))[1],
    }


def _score_mount(mount: str) -> Dict[str, str]:
    mount_map = {
        "jupiter": ("领导意愿强，行动外放", "多练习授权和节奏控制"),
        "saturn": ("谨慎务实，重视安全感", "用阶段性目标累积信心"),
        "venus": ("浪漫、重情义，富有包容", "避免过度牺牲自我"),
        "balanced": ("多方面均衡", "选择能兼顾成长与稳定的路径"),
    }
    return {
        "style": mount_map.get(mount, ("优势未明确", "记录让你兴奋或不安的场景"))[0],
        "suggestion": mount_map.get(mount, ("优势未明确", "记录让你兴奋或不安的场景"))[1],
    }


def analyze_features(features: PalmFeatures) -> List[str]:
    """Generate a concise reading based on palm features."""

    lifeline = _score_lifeline(features.lifeline_depth)
    headline = _score_headline(features.headline_curve)
    heartline = _score_heartline(features.heartline_shape)
    mount = _score_mount(features.mount_strength)

    dominant_note = (
        "主导手（右手）强调当下选择与执行风格"
        if features.dominant_hand.lower() == "right"
        else "主导手（左手）强调天赋倾向与内在动机"
    )

    summary = [
        f"能量与节奏：{lifeline['energy']}，{lifeline['suggestion']}。",
        f"思维模式：{headline['mind']}，{headline['suggestion']}。",
        f"情感关系：{heartline['relationship']}，{heartline['suggestion']}。",
        f"个人风格：{mount['style']}，{mount['suggestion']}。",
        dominant_note,
        "温馨提示：本程序为娱乐与自我反思用途，不替代医学或专业咨询。",
    ]

    return summary


def format_reading(lines: List[str]) -> str:
    return "\n".join(f"- {line}" for line in lines)


def _demo() -> None:
    demo_features = PalmFeatures(
        lifeline_depth="deep",
        headline_curve="slight",
        heartline_shape="long",
        mount_strength="balanced",
        dominant_hand="right",
    )
    reading = analyze_features(demo_features)
    print("示例解读：")
    print(format_reading(reading))


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="AI 风格手相解读示例")
    parser.add_argument("--lifeline-depth", default="medium")
    parser.add_argument("--headline-curve", default="straight")
    parser.add_argument("--heartline-shape", default="long")
    parser.add_argument("--mount-strength", default="balanced")
    parser.add_argument("--dominant-hand", default="right")
    parser.add_argument("--demo", action="store_true", help="运行示例输入")
    args = parser.parse_args()

    if args.demo:
        _demo()
        return

    features = PalmFeatures(
        lifeline_depth=args.lifeline_depth,
        headline_curve=args.headline_curve,
        heartline_shape=args.heartline_shape,
        mount_strength=args.mount_strength,
        dominant_hand=args.dominant_hand,
    )

    reading = analyze_features(features)
    print(format_reading(reading))


if __name__ == "__main__":
    main()
