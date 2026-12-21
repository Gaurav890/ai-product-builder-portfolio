#!/usr/bin/env python3
"""Check a portfolio public export's metadata and relative asset paths."""
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

def validate(root: Path):
    root = root.resolve()
    errors = []
    def check(ok, message):
        if not ok:
            errors.append(message)
    def text(value):
        return isinstance(value, str) and bool(value.strip())
    def object_(value, label):
        if isinstance(value, dict):
            return value
        errors.append(f"{label}: expected object")
        return {}
    def array(value, label):
        if isinstance(value, list):
            return value
        errors.append(f"{label}: expected array")
        return []
    def asset(value, label, extensions, assets_only=True):
        if not text(value) or "\\" in value:
            errors.append(f"{label}: expected a relative POSIX path")
            return
        p = PurePosixPath(value)
        if p.is_absolute() or '..' in p.parts or ':' in value or (assets_only and (not p.parts or p.parts[0] != 'assets')):
            errors.append(f"{label}: path must stay within public {'assets/' if assets_only else 'folder'}")
            return
        f = root / value
        try:
            target = f.resolve()
            if not target.is_relative_to(root) or any(x.is_symlink() for x in [f, *f.parents] if x != root and x.is_relative_to(root)):
                errors.append(f"{label}: unsafe symlink or path")
                return
            check(f.is_file() and f.stat().st_size > 0, f"{label}: missing or empty file")
            check(f.suffix.lower() in extensions, f"{label}: unsupported extension")
        except (OSError, ValueError):
            errors.append(f"{label}: unreadable")
    def url(value, label):
        try:
            u = urlsplit(value) if text(value) else None
            check(bool(u and u.scheme == 'https' and u.hostname and not u.username and not u.password), f"{label}: expected https URL without embedded credentials")
        except ValueError:
            errors.append(f"{label}: invalid URL")
    def required_text(obj, fields, label):
        for field in fields:
            check(text(obj.get(field)), f"{label}.{field}: expected nonempty text")
    image_ext = {'.png', '.jpg', '.jpeg', '.webp', '.svg'}
    def image(value, label):
        obj = object_(value, label)
        required_text(obj, ['caption','alt','source'], label)
        check(obj.get('kind') in ('screenshot','diagram','terminal','chart','artifact'), f"{label}.kind: unsupported")
        asset(obj.get('path'), f"{label}.path", image_ext)
    try:
        obj = object_(json.loads((root / 'project.json').read_text(encoding='utf-8')), 'project.json')
    except (OSError, ValueError) as exc:
        return [f"project.json: {exc}"]
    check(obj.get('schema_version') == 1, 'schema_version: expected 1')
    required_text(obj, ['slug','title','subtitle','summary','stage','role'], 'project')
    check(isinstance(obj.get('slug'), str) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', obj['slug']) is not None, 'slug: expected lowercase hyphenated identifier')
    for key in ['timeframe','hero','demo']:
        check(key in obj, f'{key}: required key (use null when unavailable)')
    check(obj.get('timeframe') is None or text(obj.get('timeframe')), 'timeframe: expected text or null')
    for i, tag in enumerate(array(obj.get('tags'), 'tags')):
        check(text(tag), f'tags[{i}]: expected nonempty text')
    for i, metric in enumerate(array(obj.get('metrics'), 'metrics')):
        label = f'metrics[{i}]'
        required_text(object_(metric, label), ['label','value','context'], label)
    for i, link in enumerate(array(obj.get('links'), 'links')):
        label = f'links[{i}]'
        item = object_(link, label)
        required_text(item, ['label'], label)
        url(item.get('url'), f'{label}.url')
    asset(obj.get('case_study_path'), 'case_study_path', {'.md'}, assets_only=False)
    if obj.get('hero') is not None:
        image(obj['hero'], 'hero')
    paths = set()
    for i, item in enumerate(array(obj.get('gallery'), 'gallery')):
        label = f'gallery[{i}]'
        image(item, label)
        if isinstance(item, dict) and text(item.get('path')):
            check(item['path'] not in paths, f'{label}: duplicate gallery file')
            paths.add(item['path'])
    if obj.get('demo') is not None:
        demo = object_(obj['demo'], 'demo')
        required_text(demo, ['caption'], 'demo')
        if demo.get('kind') == 'local':
            asset(demo.get('path'), 'demo.path', {'.mp4','.webm'})
        elif demo.get('kind') == 'external':
            url(demo.get('url'), 'demo.url')
        else:
            errors.append('demo.kind: expected local or external')
        check('poster_path' in demo, 'demo.poster_path: required key (use null when unavailable)')
        if demo.get('poster_path') is not None:
            asset(demo['poster_path'], 'demo.poster_path', image_ext)
    return errors

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: validate_export.py <public-folder>')
    errors = validate(Path(sys.argv[1]))
    if errors:
        for error in errors:
            print(f'ERROR: {error}')
        sys.exit(1)
    print('Export structure and referenced file paths are valid. Independently verify content, playback and publication permission.')
