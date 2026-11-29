from pathlib import Path
import re

root = Path(__file__).resolve().parent
source = (root / 'Sources/GlassPlatter/GlassPlatterView.swift').read_text()
original = (root.parent / '27TabBar-source/tools/stage.py').read_text()
assert 'public final class GlassPlatterView: UIView' in source
assert '.systemChromeMaterialLight' in source
assert 'dark ? 0.76 : 0.22' in source
assert 'dark ? 0.04 : 1' in source
assert 'sigma: CGFloat = 2.8' in source
assert 'offset: CGFloat = 8.03' in source
assert 'opacity: 0.012' in source
assert 'isUserInteractionEnabled = false' in source
assert 'private static let bodyInset: CGFloat = 2.0 / 3.0' in source
assert 'private static let chromeSideInset: CGFloat = 1.0 / 3.0' in source
assert 'private static let chromeOutset: CGFloat = 1.0 / 6.0' in source
assert 'antialias: true' in source
for forbidden in ('UITabBar', 'selectedIndex', 'UIGestureRecognizer', 'ngUseHostPosition', 'CapsuleEnds', 'Metal'):
    assert forbidden not in source, forbidden
assert source.count('let glowByte =') == 1
assert (root / 'Package.swift').is_file()
assert len(list((root / 'Sources/GlassPlatter').glob('*.swift'))) == 1
print('glass-only source checks passed')
