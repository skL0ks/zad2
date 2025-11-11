import ast
import os
import glob

def calculate_complexity(node):
    complexity = 1
    for child in ast.walk(node):
        if isinstance(child, (ast.If, ast.While, ast.For, ast.Try, ast.With)):
            complexity += 1
        elif isinstance(child, ast.BoolOp):
            complexity += len(child.values) - 1
    return complexity

def analyze_code(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    total_lines = len(lines)
    code_lines = 0
    comment_lines = 0
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        elif stripped.startswith('#'):
            comment_lines += 1
        else:
            code_lines += 1
    
    try:
        tree = ast.parse(content)
        complexity = calculate_complexity(tree)
    except:
        complexity = 0
    
    comment_percent = (comment_lines / code_lines * 100) if code_lines > 0 else 0
    
    return {
        'file': os.path.basename(filepath),
        'total_lines': total_lines,
        'code_lines': code_lines,
        'comment_lines': comment_lines,
        'complexity': complexity,
        'comment_percent': comment_percent
    }

def main():
    files = glob.glob('**/*.py', recursive=True)
    files = [f for f in files if 'venv' not in f and '.git' not in f]
    
    if not files:
        print("No Python files found")
        return
    
    results = []
    total_complexity = 0
    total_code_lines = 0
    total_comment_lines = 0
    
    print("CODE QUALITY ANALYSIS")
    print("=" * 80)
    print(f"{'File':<20} {'Lines':<6} {'Code':<6} {'Comments':<8} {'Complexity':<10} {'Comments %':<10}")
    print("-" * 80)
    
    for filepath in files:
        data = analyze_code(filepath)
        results.append(data)
        total_complexity += data['complexity']
        total_code_lines += data['code_lines']
        total_comment_lines += data['comment_lines']
        
        print(f"{data['file']:<20} {data['total_lines']:<6} {data['code_lines']:<6} "
              f"{data['comment_lines']:<8} {data['complexity']:<10} {data['comment_percent']:<10.1f}")
    
    print("-" * 80)
    
    avg_complexity = total_complexity / len(results) if results else 0
    avg_comment_percent = (total_comment_lines / total_code_lines * 100) if total_code_lines > 0 else 0
    
    print(f"\nSUMMARY:")
    print(f"Files analyzed: {len(results)}")
    print(f"Total code lines: {total_code_lines}")
    print(f"Total comment lines: {total_comment_lines}")
    print(f"Average complexity: {avg_complexity:.1f}")
    print(f"Average comment percentage: {avg_comment_percent:.1f}%")
    
    print(f"\nQUALITY ASSESSMENT:")
    if avg_complexity > 20:
        print("❌ POOR - Very high complexity, hard to maintain")
    elif avg_complexity > 10:
        print("⚠️  MEDIUM - Moderate complexity, needs attention")
    else:
        print("✅ GOOD - Low complexity, maintainable")
    
    if avg_comment_percent < 5:
        print("❌ POOR - Insufficient documentation")
    elif avg_comment_percent < 15:
        print("⚠️  MEDIUM - Could use more comments")
    else:
        print("✅ GOOD - Well documented")

if __name__ == "__main__":
    main()