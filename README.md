Last updated: 2026-12-04

# مكتبة cpsat_logutils للغة APL

مكتبة cpsat_logutils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cpsat_logutils`.

## التثبيت

```
عمار مكتبة تحميل cpsat_logutils
```

أو من داخل مشروعك:

```apl
استورد cpsat_logutils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cpsat_logutils`، فلازم تكون متسطبة:

```
pip install cpsat-logutils
```

## الكلمات اللي بتضيفها

**133 عنصراً عربياً** (الدوال: 133، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كبسات_لوجوتيلس_بارسير_سجل_بارسير` | `cpsat_logutils.parser.LogParser` | دالة |
| `كبسات_لوجوتيلس_بارسير_سجل_بارسير_بارس_بلوكس` | `cpsat_logutils.parser.LogParser.parse_blocks` | دالة |
| `كبسات_لوجوتيلس_بارسير_سجل_بارسير_جلب_بلوك_من_نوع` | `cpsat_logutils.parser.LogParser.get_block_of_type` | دالة |
| `كبسات_لوجوتيلس_بارسير_سجل_بارسير_جلب_بلوك_من_نوع_ور_لاشيء` | `cpsat_logutils.parser.LogParser.get_block_of_type_or_none` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك` | `cpsat_logutils.blocks.presolve_log.PresolveLogBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.presolve_log.PresolveLogBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.presolve_log.PresolveLogBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك_مطابقات` | `cpsat_logutils.blocks.presolve_log.PresolveLogBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك` | `cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_مطابقات` | `cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_هل_سولفيد_حسب_بريسولف` | `cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.is_solved_by_presolve` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_موديل_فينجيربرينت` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_model_fingerprint` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_نوم_فاريابليس` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_num_variables` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_نوم_كونسترينتس` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_num_constraints` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_مطابقات` | `cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك` | `cpsat_logutils.blocks.preloading_model.PreloadingModelBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.preloading_model.PreloadingModelBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.preloading_model.PreloadingModelBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك_مطابقات` | `cpsat_logutils.blocks.preloading_model.PreloadingModelBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تابليس_تابل_بلوك` | `cpsat_logutils.blocks.tables.TableBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تابليس_تابل_بلوك_إلى_بانداس` | `cpsat_logutils.blocks.tables.TableBlock.to_pandas` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك` | `cpsat_logutils.blocks.task_timing.TaskTimingBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_إلى_بانداس` | `cpsat_logutils.blocks.task_timing.TaskTimingBlock.to_pandas` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.task_timing.TaskTimingBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.task_timing.TaskTimingBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_مطابقات` | `cpsat_logutils.blocks.task_timing.TaskTimingBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك` | `cpsat_logutils.blocks.log_block.LogBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.log_block.LogBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.log_block.LogBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك_مطابقات` | `cpsat_logutils.blocks.log_block.LogBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_بارس_باراميتيرس_سطر` | `cpsat_logutils.blocks.solver.parse_parameters_line` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك` | `cpsat_logutils.blocks.solver_response.ResponseBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_إلى_قاموس` | `cpsat_logutils.blocks.solver_response.ResponseBlock.to_dict` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.solver_response.ResponseBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_جلب_جاب` | `cpsat_logutils.blocks.solver_response.ResponseBlock.get_gap` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.solver_response.ResponseBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_مطابقات` | `cpsat_logutils.blocks.solver_response.ResponseBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك` | `cpsat_logutils.blocks.solver.SolverBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_باراميتيرس` | `cpsat_logutils.blocks.solver.SolverBlock.get_parameters` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_بارسيد_فيرسيون` | `cpsat_logutils.blocks.solver.SolverBlock.get_parsed_version` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.solver.SolverBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_رقم_من_وركيرس` | `cpsat_logutils.blocks.solver.SolverBlock.get_number_of_workers` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_فيرسيون` | `cpsat_logutils.blocks.solver.SolverBlock.get_version` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.solver.SolverBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_مطابقات` | `cpsat_logutils.blocks.solver.SolverBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيون_ريبوسيتوريس_سولوتيون_ريبوسيتوريس_بلوك` | `cpsat_logutils.blocks.solution_repositories.SolutionRepositoriesBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيون_ريبوسيتوريس_سولوتيون_ريبوسيتوريس_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.solution_repositories.SolutionRepositoriesBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيون_ريبوسيتوريس_سولوتيون_ريبوسيتوريس_بلوك_مطابقات` | `cpsat_logutils.blocks.solution_repositories.SolutionRepositoriesBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك` | `cpsat_logutils.blocks.solutions.SolutionsBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.solutions.SolutionsBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_جلب_نوم_سولوتيونس` | `cpsat_logutils.blocks.solutions.SolutionsBlock.get_num_solutions` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.solutions.SolutionsBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_مطابقات` | `cpsat_logutils.blocks.solutions.SolutionsBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك` | `cpsat_logutils.blocks.search_stats.SearchStatsBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.search_stats.SearchStatsBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.search_stats.SearchStatsBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك_مطابقات` | `cpsat_logutils.blocks.search_stats.SearchStatsBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_ابلي_ورتولس_911_وركاراوند` | `cpsat_logutils.blocks.search_progress.apply_ortools911_workaround` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_بارس_وقت` | `cpsat_logutils.blocks.search_progress.parse_time` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت` | `cpsat_logutils.blocks.search_progress.BoundEvent` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_بارس` | `cpsat_logutils.blocks.search_progress.BoundEvent.parse` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_جلب_جاب` | `cpsat_logutils.blocks.search_progress.BoundEvent.get_gap` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_هل_لوير_باوند` | `cpsat_logutils.blocks.search_progress.BoundEvent.is_lower_bound` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_هل_وبير_باوند` | `cpsat_logutils.blocks.search_progress.BoundEvent.is_upper_bound` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك` | `cpsat_logutils.blocks.search_progress.SearchProgressBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_بريسولف_وقت` | `cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_presolve_time` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_يفينتس` | `cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_events` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_مطابقات` | `cpsat_logutils.blocks.search_progress.SearchProgressBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_كالكولات_جاب` | `cpsat_logutils.blocks.search_progress.calculate_gap` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_موديل_يفينت` | `cpsat_logutils.blocks.search_progress.ModelEvent` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_موديل_يفينت_بارس` | `cpsat_logutils.blocks.search_progress.ModelEvent.parse` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_وبج_يفينت` | `cpsat_logutils.blocks.search_progress.ObjEvent` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_وبج_يفينت_بارس` | `cpsat_logutils.blocks.search_progress.ObjEvent.parse` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_وبج_يفينت_جلب_جاب` | `cpsat_logutils.blocks.search_progress.ObjEvent.get_gap` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك` | `cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك_جلب_بريسولف_وقت` | `cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock.get_presolve_time` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك_مطابقات` | `cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك` | `cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك_مطابقات` | `cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك` | `cpsat_logutils.blocks.lp_stats.LpStatsBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.lp_stats.LpStatsBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.lp_stats.LpStatsBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك_مطابقات` | `cpsat_logutils.blocks.lp_stats.LpStatsBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك` | `cpsat_logutils.blocks.lp_pool.LpPoolBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.lp_pool.LpPoolBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.lp_pool.LpPoolBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك_مطابقات` | `cpsat_logutils.blocks.lp_pool.LpPoolBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك` | `cpsat_logutils.blocks.lp_debug.LpDebugBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.lp_debug.LpDebugBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.lp_debug.LpDebugBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك_مطابقات` | `cpsat_logutils.blocks.lp_debug.LpDebugBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك` | `cpsat_logutils.blocks.lp_dimension.LpDimensionBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.lp_dimension.LpDimensionBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.lp_dimension.LpDimensionBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك_مطابقات` | `cpsat_logutils.blocks.lp_dimension.LpDimensionBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك` | `cpsat_logutils.blocks.lp_cut.LpCutBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.lp_cut.LpCutBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.lp_cut.LpCutBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك_مطابقات` | `cpsat_logutils.blocks.lp_cut.LpCutBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك` | `cpsat_logutils.blocks.ls_stats.LsStatsBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.ls_stats.LsStatsBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.ls_stats.LsStatsBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك_مطابقات` | `cpsat_logutils.blocks.ls_stats.LsStatsBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك` | `cpsat_logutils.blocks.lns_stats.LnsStatsBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.lns_stats.LnsStatsBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.lns_stats.LnsStatsBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك_مطابقات` | `cpsat_logutils.blocks.lns_stats.LnsStatsBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك` | `cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك_مطابقات` | `cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك` | `cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك_مطابقات` | `cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك` | `cpsat_logutils.blocks.initial_model.InitialModelBlock` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_تيتل` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.get_title` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_موديل_فينجيربرينت` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.get_model_fingerprint` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_نوم_فاريابليس` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.get_num_variables` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_نوم_كونسترينتس` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.get_num_constraints` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_هيلب` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.get_help` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_مطابقات` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.matches` | دالة |
| `كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_هل_وبتيميزاتيون` | `cpsat_logutils.blocks.initial_model.InitialModelBlock.is_optimization` | دالة |
