"""Demo script showing basic usage."""

import sys
import os

# Fix Windows encoding issue - safer approach
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
        except Exception:
            pass

from core import KnowledgeBase, AssessmentEngine
from rich.console import Console
from rich.table import Table
from rich import box

def demo_knowledge_base():
    """Demonstrate knowledge base features."""
    console = Console()
    console.print("\n[bold cyan]📚 知识库演示[/bold cyan]\n")

    kb = KnowledgeBase()

    # Show risk summary
    table = Table(title="安全风险概览", box=box.ROUNDED)
    table.add_column("类别", style="cyan")
    table.add_column("数量", style="white")

    table.add_row("OWASP LLM Top 10", str(len(kb.owasp_risks)))
    table.add_row("AI Agent Top 10", str(len(kb.agent_risks)))
    table.add_row("总计", str(len(kb.get_all_risks())))

    console.print(table)

    # Show critical risks
    console.print("\n[bold red]🔴 严重风险:[/bold red]\n")
    critical_risks = kb.get_risks_by_severity("Critical")

    for risk in critical_risks[:3]:  # Show first 3
        console.print(f"• {risk.id}: {risk.name_zh}")
        console.print(f"  {risk.description_zh}\n")

def demo_search():
    """Demonstrate search functionality."""
    console = Console()
    console.print("\n[bold cyan]🔍 搜索演示[/bold cyan]\n")

    kb = KnowledgeBase()

    # Search for "注入"
    results = kb.search_risks("注入", language="zh")
    console.print(f"搜索 '注入' 找到 {len(results)} 个结果:\n")

    for risk in results:
        console.print(f"• {risk.id}: {risk.name_zh}")

def demo_assessment_questions():
    """Demonstrate assessment questions."""
    console = Console()
    console.print("\n[bold cyan]❓ 评估问题示例[/bold cyan]\n")

    kb = KnowledgeBase()

    # Get first risk
    risk = kb.owasp_risks[0]

    console.print(f"[bold]{risk.name_zh}[/bold] ({risk.severity})\n")
    console.print(f"{risk.description_zh}\n")

    console.print("[bold]评估问题:[/bold]\n")
    for i, question in enumerate(risk.assessment_questions, 1):
        console.print(f"{i}. {question}")

def main():
    """Run demo."""
    console = Console()

    console.print("\n" + "=" * 60)
    console.print("[bold green]LLM Security Consultant - 功能演示[/bold green]")
    console.print("=" * 60)

    demo_knowledge_base()
    demo_search()
    demo_assessment_questions()

    console.print("\n" + "=" * 60)
    console.print("\n[bold]开始完整评估:[/bold]")
    console.print("运行: [cyan]python -m cli.main[/cyan]\n")

if __name__ == '__main__':
    main()
