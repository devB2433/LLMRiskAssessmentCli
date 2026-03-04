"""Interactive CLI for LLM Security Consultant."""

import sys
from typing import Optional
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.markdown import Markdown
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich import box

from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory

from core import KnowledgeBase, LLMClient, AssessmentEngine
from core.interactive_selector import InteractiveSelector
from core.category_selector import RiskCategoryManager
from core.assessment_mode import AssessmentModeManager, AssessmentMode
from core.question_enhancer import QuestionEnhancer


class InteractiveCLI:
    """Interactive command-line interface."""

    def __init__(self, language: str = 'zh', config=None):
        self.console = Console()
        self.language = language
        self.config = config  # 配置管理器
        self.kb = KnowledgeBase(language=language)  # 传递语言参数
        self.llm: Optional[LLMClient] = None
        self.engine: Optional[AssessmentEngine] = None
        self.category_manager = RiskCategoryManager(language=language)  # 类别管理器
        self.mode_manager = AssessmentModeManager(language=language)  # 评估模式管理器
        self.question_enhancer = QuestionEnhancer()  # 问题增强器

        # 如果有配置，应用配置
        if config:
            self.language = config.assessment.language

        # Initialize PromptSession with error handling for non-interactive environments
        try:
            self.session = PromptSession(
                history=FileHistory(str(Path.home() / '.llm_security_history'))
            )
        except Exception:
            # Fallback for non-interactive environments (like bash in Windows)
            self.session = None

        # Try to initialize LLM client
        try:
            self.llm = LLMClient()
            self.llm_available = True
        except ValueError:
            self.llm_available = False

    def show_welcome(self):
        """Display welcome message."""
        if self.language == 'zh':
            welcome_text = """
# 🛡️ LLM Security Consultant

AI Agent 安全咨询平台

**功能特性:**
- 🔍 交互式安全评估
- 📊 OWASP LLM Top 10 + AI Agent Top 10
- 🤖 AI辅助分析 (需要 ZHIPUAI_API_KEY)
- 📝 多格式报告生成

**可用命令:**
- `start` - 开始安全评估
- `quick` - 快速检查模式
- `risks` - 查看风险列表
- `search <keyword>` - 搜索风险
- `help` - 显示帮助
- `exit` - 退出程序
"""
        else:
            welcome_text = """
# 🛡️ LLM Security Consultant

AI Agent Security Assessment Platform

**Features:**
- 🔍 Interactive security assessment
- 📊 OWASP LLM Top 10 + AI Agent Top 10
- 🤖 AI-powered analysis (requires ZHIPUAI_API_KEY)
- 📝 Multi-format report generation

**Available Commands:**
- `start` - Start security assessment
- `quick` - Quick check mode
- `risks` - View risk list
- `search <keyword>` - Search risks
- `help` - Show help
- `exit` - Exit program
"""

        self.console.print(Panel(
            Markdown(welcome_text),
            border_style="blue",
            box=box.ROUNDED
        ))

        if not self.llm_available:
            warning = "⚠️  ZHIPUAI_API_KEY 未设置，AI分析功能不可用" if self.language == 'zh' \
                else "⚠️  ZHIPUAI_API_KEY not set, AI analysis unavailable"
            self.console.print(f"[yellow]{warning}[/yellow]\n")

    def run(self):
        """Main CLI loop."""
        self.show_welcome()

        while True:
            try:
                # Get user input
                if self.session:
                    user_input = self.session.prompt(
                        "\n> ",
                        auto_suggest=AutoSuggestFromHistory()
                    ).strip()
                else:
                    # Fallback to basic input for non-interactive environments
                    user_input = input("\n> ").strip()

                if not user_input:
                    continue

                # Parse command
                parts = user_input.split(maxsplit=1)
                command = parts[0].lower()
                args = parts[1] if len(parts) > 1 else ""

                # Handle commands
                if command in ['exit', 'quit', 'q']:
                    self.handle_exit()
                    break
                elif command == 'start':
                    self.handle_start_assessment()
                elif command == 'quick':
                    self.handle_quick_check()
                elif command == 'risks':
                    self.handle_list_risks()
                elif command == 'search':
                    self.handle_search(args)
                elif command == 'help':
                    self.show_welcome()
                else:
                    error_msg = f"未知命令: {command}. 输入 'help' 查看帮助。" if self.language == 'zh' \
                        else f"Unknown command: {command}. Type 'help' for assistance."
                    self.console.print(f"[red]{error_msg}[/red]")

            except KeyboardInterrupt:
                self.console.print("\n[yellow]使用 'exit' 退出程序[/yellow]" if self.language == 'zh'
                                   else "\n[yellow]Use 'exit' to quit[/yellow]")
            except Exception as e:
                self.console.print(f"[red]错误: {str(e)}[/red]")

    def handle_start_assessment(self):
        """Start comprehensive assessment."""
        if self.language == 'zh':
            self.console.print("\n[bold cyan]🔍 开始安全评估[/bold cyan]\n")
        else:
            self.console.print("\n[bold cyan]🔍 Starting Security Assessment[/bold cyan]\n")

        # Step 1: Select assessment mode
        try:
            mode_choices = self.mode_manager.get_mode_choices()
            mode_options = []
            for choice in mode_choices:
                mode_options.append({
                    'label': choice['label'],
                    'value': choice['id']
                })

            mode_msg = "选择评估模式" if self.language == 'zh' else "Select assessment mode"
            selected_mode = InteractiveSelector.select_answer_option(
                mode_msg,
                mode_options,
                self.language
            )

            if not selected_mode:
                self.console.print("[yellow]未选择模式，已取消评估[/yellow]" if self.language == 'zh'
                                   else "[yellow]No mode selected, assessment cancelled[/yellow]")
                return

            # Set mode
            self.mode_manager.set_mode(AssessmentMode(selected_mode))
            mode_desc = self.mode_manager.get_mode_description()
            self.console.print(f"[green]✓ {mode_desc}[/green]\n")

        except KeyboardInterrupt:
            self.console.print("\n[yellow]已取消[/yellow]" if self.language == 'zh' else "\n[yellow]Cancelled[/yellow]")
            return

        # Step 2: Select categories using interactive selector
        try:
            # Get category selection prompt data
            prompt_data = self.category_manager.get_selection_prompt()
            selected_categories = InteractiveSelector.select_categories(
                prompt_data['categories'],
                self.language
            )

            if not selected_categories:
                self.console.print("[yellow]未选择任何类别，已取消评估[/yellow]" if self.language == 'zh'
                                   else "[yellow]No categories selected, assessment cancelled[/yellow]")
                return

            self.category_manager.select_categories(selected_categories)

        except KeyboardInterrupt:
            self.console.print("\n[yellow]已取消[/yellow]" if self.language == 'zh' else "\n[yellow]Cancelled[/yellow]")
            return

        # Initialize engine
        self.engine = AssessmentEngine(
            self.kb,
            self.llm if self.llm_available else None,
            self.language
        )
        self.engine.start_assessment()

        # Filter risks by selected categories
        all_risks = self.kb.get_all_risks()
        filtered_risks = self.category_manager.filter_risks_by_categories(all_risks)

        # Update engine with filtered risks
        self.engine.risks_to_assess = [risk.id for risk in filtered_risks]

        # Run assessment loop
        self._run_assessment_loop()

    def _run_assessment_loop(self):
        """Run the assessment question loop."""
        question_count = 0

        try:
            while True:
                next_q = self.engine.get_next_question()

                if next_q is None:
                    # Assessment complete
                    self._finalize_assessment()
                    break

                question_count += 1

                # Display progress
                progress_pct = int(next_q['progress'] * 100)
                self.console.print(f"\n[dim]进度: {progress_pct}%[/dim]" if self.language == 'zh'
                                   else f"\n[dim]Progress: {progress_pct}%[/dim]")

                # Display risk context
                risk_panel = Panel(
                    f"[bold]{next_q['risk_name']}[/bold]\n"
                    f"严重程度: [{'red' if next_q['severity'] == 'Critical' else 'yellow'}]{next_q['severity']}[/]\n"
                    f"问题 {next_q['question_index'] + 1}/{next_q['total_questions']}",
                    border_style="cyan",
                    box=box.ROUNDED
                )
                self.console.print(risk_panel)

                # Display question
                self.console.print(f"\n[bold white]{next_q['question']}[/bold white]")

                # Display explanation and hints from config file
                question_obj = next_q.get('question_obj')
                if question_obj:
                    # Display explanation (问题解读)
                    if question_obj.explanation:
                        label = "【问题解读】" if self.language == 'zh' else "【Explanation】"
                        self.console.print(f"[cyan]{label}：{question_obj.explanation}[/cyan]")

                    # Display hints (提示)
                    if question_obj.hints and len(question_obj.hints) > 0:
                        label = "【提示】" if self.language == 'zh' else "【Hint】"
                        self.console.print(f"[yellow]{label}：{question_obj.hints[0]}[/yellow]\n")
                    else:
                        self.console.print()  # Add blank line
                else:
                    self.console.print()  # Add blank line if no question object

                # 获取答案选项（从配置文件）
                answer_options = next_q.get('answer_options', [])

                # 转换选项格式为字典列表
                formatted_options = []
                if answer_options:
                    # 使用配置文件中的答案选项
                    for opt in answer_options:
                        label = opt.label_zh if self.language == 'zh' else opt.label
                        formatted_options.append({
                            'label': label,
                            'value': opt.value
                        })
                else:
                    # Fallback: 使用默认的是/否选项
                    if self.language == 'zh':
                        formatted_options = [
                            {'label': '是', 'value': 'yes'},
                            {'label': '否', 'value': 'no'},
                            {'label': '不确定', 'value': 'unknown'}
                        ]
                    else:
                        formatted_options = [
                            {'label': 'Yes', 'value': 'yes'},
                            {'label': 'No', 'value': 'no'},
                            {'label': 'Unknown', 'value': 'unknown'}
                        ]

                # 添加退出选项
                formatted_options.append({
                    'label': '🚪 退出评估' if self.language == 'zh' else '🚪 Exit assessment',
                    'value': '__exit__'
                })

                # 使用交互式选择器获取答案
                try:
                    # 不重复显示问题，只显示选择提示
                    select_prompt = "请选择答案" if self.language == 'zh' else "Select answer"
                    answer = InteractiveSelector.select_answer_option(
                        select_prompt,
                        formatted_options,
                        self.language
                    )

                    if answer is None:
                        # 用户取消，跳过此问题
                        answer = "Skipped"
                    elif answer == '__exit__':
                        # 用户选择退出
                        raise KeyboardInterrupt

                except KeyboardInterrupt:
                    # 用户中断，重新抛出以便外层处理
                    raise

                # Record answer
                self.engine.record_answer(
                    next_q['risk_id'],
                    next_q['question'],
                    answer
                )

                # Smart skip logic based on assessment mode
                # Only check after answering the first question (index 0)
                if next_q['question_index'] == 0 and next_q['total_questions'] > 1:
                    # Get current risk answers (should have 1 answer now)
                    risk_answers = {}
                    if next_q['risk_id'] in self.engine.current_assessment:
                        # Build dict of question -> answer
                        for ans_obj in self.engine.current_assessment[next_q['risk_id']].answers:
                            risk_answers[ans_obj.question] = ans_obj.answer

                    # Check if should auto-skip (智能模式自动跳过)
                    should_skip = self.mode_manager.auto_skip_decision(risk_answers)

                    if should_skip:
                        # Auto-skip remaining questions in smart mode
                        risk = self.engine.kb.get_risk_by_id(next_q['risk_id'])
                        for i in range(next_q['question_index'] + 1, len(risk.assessment_questions)):
                            self.engine.record_answer(
                                next_q['risk_id'],
                                risk.assessment_questions[i],
                                "Skipped"
                            )
                        # Show skip message
                        skipped_count = next_q['total_questions'] - next_q['question_index'] - 1
                        skip_msg = f"[yellow]智能跳过：已自动跳过该风险的剩余 {skipped_count} 个问题[/yellow]" if self.language == 'zh' else f"[yellow]Smart skip: Auto-skipped {skipped_count} remaining questions[/yellow]"
                        self.console.print(skip_msg)

        except KeyboardInterrupt:
            # User wants to exit the assessment
            self.console.print("\n\n[yellow]⚠️  评估已中断[/yellow]" if self.language == 'zh'
                               else "\n\n[yellow]⚠️  Assessment interrupted[/yellow]")

            # Ask if user wants to save partial results
            try:
                save = Confirm.ask(
                    "是否保存当前进度?" if self.language == 'zh' else "Save current progress?",
                    default=True
                )
                if save and question_count > 0:
                    self.console.print("[cyan]正在保存部分结果...[/cyan]" if self.language == 'zh'
                                       else "[cyan]Saving partial results...[/cyan]")
                    self._finalize_assessment()
                else:
                    self.console.print("[dim]已放弃评估结果[/dim]" if self.language == 'zh'
                                       else "[dim]Assessment results discarded[/dim]")
            except KeyboardInterrupt:
                # User really wants to exit
                self.console.print("\n[dim]已退出[/dim]" if self.language == 'zh' else "\n[dim]Exited[/dim]")
                return

    def _finalize_assessment(self):
        """Finalize and display assessment results."""
        if self.language == 'zh':
            self.console.print("\n[bold green]✅ 评估完成！正在生成报告...[/bold green]\n")
        else:
            self.console.print("\n[bold green]✅ Assessment Complete! Generating report...[/bold green]\n")

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            task = progress.add_task("分析中..." if self.language == 'zh' else "Analyzing...", total=None)
            results = self.engine.finalize_assessment()
            progress.update(task, completed=True)

        # Display summary
        self._display_summary(results['summary'])

        # Ask about detailed report
        if Confirm.ask("\n生成详细报告?" if self.language == 'zh' else "\nGenerate detailed report?", default=True):
            self._generate_report(results)

    def _display_summary(self, summary: dict):
        """Display assessment summary."""
        table = Table(title="评估摘要" if self.language == 'zh' else "Assessment Summary", box=box.ROUNDED)

        if self.language == 'zh':
            table.add_column("指标", style="cyan")
            table.add_column("值", style="white")

            table.add_row("评估风险数", str(summary['total_risks_assessed']))
            table.add_row("平均安全分数", f"{summary['average_security_score']}/100")
            table.add_row("整体态势", summary['overall_posture'])
            table.add_row("严重问题", str(summary['severity_distribution']['Critical']))
            table.add_row("高风险问题", str(summary['severity_distribution']['High']))
            table.add_row("中风险问题", str(summary['severity_distribution']['Medium']))
            table.add_row("低风险问题", str(summary['severity_distribution']['Low']))
        else:
            table.add_column("Metric", style="cyan")
            table.add_column("Value", style="white")

            table.add_row("Risks Assessed", str(summary['total_risks_assessed']))
            table.add_row("Avg Security Score", f"{summary['average_security_score']}/100")
            table.add_row("Overall Posture", summary['overall_posture'])
            table.add_row("Critical Issues", str(summary['severity_distribution']['Critical']))
            table.add_row("High Risk Issues", str(summary['severity_distribution']['High']))
            table.add_row("Medium Risk Issues", str(summary['severity_distribution']['Medium']))
            table.add_row("Low Risk Issues", str(summary['severity_distribution']['Low']))

        self.console.print(table)

    def _generate_report(self, results: dict):
        """Generate and save report."""
        from reports import MarkdownReport, HTMLReport, JSONReport

        # Ask for format
        if self.language == 'zh':
            format_prompt = "选择报告格式:\n1. Markdown\n2. HTML\n3. JSON\n4. 全部\n\n选择 (1-4)"
        else:
            format_prompt = "Select report format:\n1. Markdown\n2. HTML\n3. JSON\n4. All\n\nChoice (1-4)"

        format_choice = Prompt.ask(format_prompt, choices=['1', '2', '3', '4'], default='1')

        output_dir = Path('reports_output')
        output_dir.mkdir(exist_ok=True)

        if format_choice in ['1', '4']:
            md_report = MarkdownReport(self.language)
            md_path = md_report.generate(results, output_dir)
            self.console.print(f"[green]✓ Markdown报告: {md_path}[/green]")

        if format_choice in ['2', '4']:
            html_report = HTMLReport(self.language)
            html_path = html_report.generate(results, output_dir)
            self.console.print(f"[green]✓ HTML报告: {html_path}[/green]")

        if format_choice in ['3', '4']:
            json_report = JSONReport()
            json_path = json_report.generate(results, output_dir)
            self.console.print(f"[green]✓ JSON报告: {json_path}[/green]")

    def handle_quick_check(self):
        """Quick security check."""
        msg = "快速检查功能开发中..." if self.language == 'zh' else "Quick check feature coming soon..."
        self.console.print(f"[yellow]{msg}[/yellow]")

    def handle_list_risks(self):
        """List all security risks."""
        risks = self.kb.get_all_risks()

        table = Table(title="安全风险列表" if self.language == 'zh' else "Security Risks", box=box.ROUNDED)
        table.add_column("ID", style="cyan")
        table.add_column("名称" if self.language == 'zh' else "Name", style="white")
        table.add_column("严重程度" if self.language == 'zh' else "Severity", style="yellow")

        for risk in risks:
            name = risk.name  # 已经是本地化的
            severity_color = "red" if risk.severity == "Critical" else "yellow"
            table.add_row(risk.id, name, f"[{severity_color}]{risk.severity}[/]")

        self.console.print(table)

    def handle_search(self, keyword: str):
        """Search risks by keyword."""
        if not keyword:
            self.console.print("[red]请提供搜索关键词[/red]" if self.language == 'zh'
                               else "[red]Please provide search keyword[/red]")
            return

        results = self.kb.search_risks(keyword, self.language)

        if not results:
            self.console.print(f"[yellow]未找到匹配的风险[/yellow]" if self.language == 'zh'
                               else f"[yellow]No matching risks found[/yellow]")
            return

        self.console.print(f"\n[bold]找到 {len(results)} 个结果:[/bold]\n" if self.language == 'zh'
                           else f"\n[bold]Found {len(results)} results:[/bold]\n")

        for risk in results:
            name = risk.name  # 已经是本地化的
            desc = risk.description  # 已经是本地化的
            self.console.print(Panel(
                f"[bold]{risk.id}: {name}[/bold]\n{desc}",
                border_style="cyan"
            ))

    def handle_exit(self):
        """Handle exit command."""
        msg = "感谢使用 LLM Security Consultant！" if self.language == 'zh' \
            else "Thank you for using LLM Security Consultant!"
        self.console.print(f"\n[bold green]{msg}[/bold green]\n")
