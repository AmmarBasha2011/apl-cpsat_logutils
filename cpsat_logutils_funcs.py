"""مولّد تلقائياً — مكتبة cpsat_logutils لـ APL.

مكتبة cpsat_logutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cpsat_logutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPSAT_LOGUTILS_FUNCS = {
    "كبسات_لوجوتيلس_بارسير_سجل_بارسير": "cpsat_logutils.parser.LogParser",
    "كبسات_لوجوتيلس_بارسير_سجل_بارسير_بارس_بلوكس": "cpsat_logutils.parser.LogParser.parse_blocks",
    "كبسات_لوجوتيلس_بارسير_سجل_بارسير_جلب_بلوك_من_نوع": "cpsat_logutils.parser.LogParser.get_block_of_type",
    "كبسات_لوجوتيلس_بارسير_سجل_بارسير_جلب_بلوك_من_نوع_ور_لاشيء": "cpsat_logutils.parser.LogParser.get_block_of_type_or_none",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك": "cpsat_logutils.blocks.presolve_log.PresolveLogBlock",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك_جلب_تيتل": "cpsat_logutils.blocks.presolve_log.PresolveLogBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك_جلب_هيلب": "cpsat_logutils.blocks.presolve_log.PresolveLogBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سجل_بريسولف_سجل_بلوك_مطابقات": "cpsat_logutils.blocks.presolve_log.PresolveLogBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك": "cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_جلب_تيتل": "cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_جلب_هيلب": "cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_مطابقات": "cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_بريسولف_سوماري_بريسولف_سوماري_بلوك_هل_سولفيد_حسب_بريسولف": "cpsat_logutils.blocks.presolve_summary.PresolveSummaryBlock.is_solved_by_presolve",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_تيتل": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_موديل_فينجيربرينت": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_model_fingerprint",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_نوم_فاريابليس": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_num_variables",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_نوم_كونسترينتس": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_num_constraints",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_جلب_هيلب": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_بريسولفيد_موديل_بريسولفيد_موديل_بلوك_مطابقات": "cpsat_logutils.blocks.presolved_model.PresolvedModelBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك": "cpsat_logutils.blocks.preloading_model.PreloadingModelBlock",
    "كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك_جلب_تيتل": "cpsat_logutils.blocks.preloading_model.PreloadingModelBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك_جلب_هيلب": "cpsat_logutils.blocks.preloading_model.PreloadingModelBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_بريلودينج_موديل_بريلودينج_موديل_بلوك_مطابقات": "cpsat_logutils.blocks.preloading_model.PreloadingModelBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_تابليس_تابل_بلوك": "cpsat_logutils.blocks.tables.TableBlock",
    "كبسات_لوجوتيلس_بلوكس_تابليس_تابل_بلوك_إلى_بانداس": "cpsat_logutils.blocks.tables.TableBlock.to_pandas",
    "كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك": "cpsat_logutils.blocks.task_timing.TaskTimingBlock",
    "كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_إلى_بانداس": "cpsat_logutils.blocks.task_timing.TaskTimingBlock.to_pandas",
    "كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_جلب_تيتل": "cpsat_logutils.blocks.task_timing.TaskTimingBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_جلب_هيلب": "cpsat_logutils.blocks.task_timing.TaskTimingBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_تاسك_تيمينج_تاسك_تيمينج_بلوك_مطابقات": "cpsat_logutils.blocks.task_timing.TaskTimingBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك": "cpsat_logutils.blocks.log_block.LogBlock",
    "كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك_جلب_تيتل": "cpsat_logutils.blocks.log_block.LogBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك_جلب_هيلب": "cpsat_logutils.blocks.log_block.LogBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سجل_بلوك_سجل_بلوك_مطابقات": "cpsat_logutils.blocks.log_block.LogBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سولفير_بارس_باراميتيرس_سطر": "cpsat_logutils.blocks.solver.parse_parameters_line",
    "كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك": "cpsat_logutils.blocks.solver_response.ResponseBlock",
    "كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_إلى_قاموس": "cpsat_logutils.blocks.solver_response.ResponseBlock.to_dict",
    "كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_جلب_تيتل": "cpsat_logutils.blocks.solver_response.ResponseBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_جلب_جاب": "cpsat_logutils.blocks.solver_response.ResponseBlock.get_gap",
    "كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_جلب_هيلب": "cpsat_logutils.blocks.solver_response.ResponseBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سولفير_ريسبونس_ريسبونس_بلوك_مطابقات": "cpsat_logutils.blocks.solver_response.ResponseBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك": "cpsat_logutils.blocks.solver.SolverBlock",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_باراميتيرس": "cpsat_logutils.blocks.solver.SolverBlock.get_parameters",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_بارسيد_فيرسيون": "cpsat_logutils.blocks.solver.SolverBlock.get_parsed_version",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_تيتل": "cpsat_logutils.blocks.solver.SolverBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_رقم_من_وركيرس": "cpsat_logutils.blocks.solver.SolverBlock.get_number_of_workers",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_فيرسيون": "cpsat_logutils.blocks.solver.SolverBlock.get_version",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_جلب_هيلب": "cpsat_logutils.blocks.solver.SolverBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سولفير_سولفير_بلوك_مطابقات": "cpsat_logutils.blocks.solver.SolverBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سولوتيون_ريبوسيتوريس_سولوتيون_ريبوسيتوريس_بلوك": "cpsat_logutils.blocks.solution_repositories.SolutionRepositoriesBlock",
    "كبسات_لوجوتيلس_بلوكس_سولوتيون_ريبوسيتوريس_سولوتيون_ريبوسيتوريس_بلوك_جلب_تيتل": "cpsat_logutils.blocks.solution_repositories.SolutionRepositoriesBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سولوتيون_ريبوسيتوريس_سولوتيون_ريبوسيتوريس_بلوك_مطابقات": "cpsat_logutils.blocks.solution_repositories.SolutionRepositoriesBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك": "cpsat_logutils.blocks.solutions.SolutionsBlock",
    "كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_جلب_تيتل": "cpsat_logutils.blocks.solutions.SolutionsBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_جلب_نوم_سولوتيونس": "cpsat_logutils.blocks.solutions.SolutionsBlock.get_num_solutions",
    "كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_جلب_هيلب": "cpsat_logutils.blocks.solutions.SolutionsBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سولوتيونس_سولوتيونس_بلوك_مطابقات": "cpsat_logutils.blocks.solutions.SolutionsBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك": "cpsat_logutils.blocks.search_stats.SearchStatsBlock",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك_جلب_تيتل": "cpsat_logutils.blocks.search_stats.SearchStatsBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك_جلب_هيلب": "cpsat_logutils.blocks.search_stats.SearchStatsBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_إحصاءات_سيرتش_إحصاءات_بلوك_مطابقات": "cpsat_logutils.blocks.search_stats.SearchStatsBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_ابلي_ورتولس_911_وركاراوند": "cpsat_logutils.blocks.search_progress.apply_ortools911_workaround",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_بارس_وقت": "cpsat_logutils.blocks.search_progress.parse_time",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت": "cpsat_logutils.blocks.search_progress.BoundEvent",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_بارس": "cpsat_logutils.blocks.search_progress.BoundEvent.parse",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_جلب_جاب": "cpsat_logutils.blocks.search_progress.BoundEvent.get_gap",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_هل_لوير_باوند": "cpsat_logutils.blocks.search_progress.BoundEvent.is_lower_bound",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_باوند_يفينت_هل_وبير_باوند": "cpsat_logutils.blocks.search_progress.BoundEvent.is_upper_bound",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك": "cpsat_logutils.blocks.search_progress.SearchProgressBlock",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_بريسولف_وقت": "cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_presolve_time",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_تيتل": "cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_هيلب": "cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_جلب_يفينتس": "cpsat_logutils.blocks.search_progress.SearchProgressBlock.get_events",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_سيرتش_بروجريس_بلوك_مطابقات": "cpsat_logutils.blocks.search_progress.SearchProgressBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_كالكولات_جاب": "cpsat_logutils.blocks.search_progress.calculate_gap",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_موديل_يفينت": "cpsat_logutils.blocks.search_progress.ModelEvent",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_موديل_يفينت_بارس": "cpsat_logutils.blocks.search_progress.ModelEvent.parse",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_وبج_يفينت": "cpsat_logutils.blocks.search_progress.ObjEvent",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_وبج_يفينت_بارس": "cpsat_logutils.blocks.search_progress.ObjEvent.parse",
    "كبسات_لوجوتيلس_بلوكس_سيرتش_بروجريس_وبج_يفينت_جلب_جاب": "cpsat_logutils.blocks.search_progress.ObjEvent.get_gap",
    "كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك": "cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock",
    "كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك_جلب_بريسولف_وقت": "cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock.get_presolve_time",
    "كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك_جلب_هيلب": "cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_سيكوينتيال_سيرتش_بروجريس_سيكوينتيال_سيرتش_بروجريس_بلوك_مطابقات": "cpsat_logutils.blocks.sequential_search_progress.SequentialSearchProgressBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك": "cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock",
    "كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك_جلب_تيتل": "cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك_جلب_هيلب": "cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_كلاوسيس_شاريد_كلاوسيس_شاريد_بلوك_مطابقات": "cpsat_logutils.blocks.clauses_shared.ClausesSharedBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك": "cpsat_logutils.blocks.lp_stats.LpStatsBlock",
    "كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك_جلب_تيتل": "cpsat_logutils.blocks.lp_stats.LpStatsBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك_جلب_هيلب": "cpsat_logutils.blocks.lp_stats.LpStatsBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لب_إحصاءات_لب_إحصاءات_بلوك_مطابقات": "cpsat_logutils.blocks.lp_stats.LpStatsBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك": "cpsat_logutils.blocks.lp_pool.LpPoolBlock",
    "كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك_جلب_تيتل": "cpsat_logutils.blocks.lp_pool.LpPoolBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك_جلب_هيلب": "cpsat_logutils.blocks.lp_pool.LpPoolBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لب_بول_لب_بول_بلوك_مطابقات": "cpsat_logutils.blocks.lp_pool.LpPoolBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك": "cpsat_logutils.blocks.lp_debug.LpDebugBlock",
    "كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك_جلب_تيتل": "cpsat_logutils.blocks.lp_debug.LpDebugBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك_جلب_هيلب": "cpsat_logutils.blocks.lp_debug.LpDebugBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لب_ديبوج_لب_ديبوج_بلوك_مطابقات": "cpsat_logutils.blocks.lp_debug.LpDebugBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك": "cpsat_logutils.blocks.lp_dimension.LpDimensionBlock",
    "كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك_جلب_تيتل": "cpsat_logutils.blocks.lp_dimension.LpDimensionBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك_جلب_هيلب": "cpsat_logutils.blocks.lp_dimension.LpDimensionBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لب_ديمينسيون_لب_ديمينسيون_بلوك_مطابقات": "cpsat_logutils.blocks.lp_dimension.LpDimensionBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك": "cpsat_logutils.blocks.lp_cut.LpCutBlock",
    "كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك_جلب_تيتل": "cpsat_logutils.blocks.lp_cut.LpCutBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك_جلب_هيلب": "cpsat_logutils.blocks.lp_cut.LpCutBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لب_كوت_لب_كوت_بلوك_مطابقات": "cpsat_logutils.blocks.lp_cut.LpCutBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك": "cpsat_logutils.blocks.ls_stats.LsStatsBlock",
    "كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك_جلب_تيتل": "cpsat_logutils.blocks.ls_stats.LsStatsBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك_جلب_هيلب": "cpsat_logutils.blocks.ls_stats.LsStatsBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لس_إحصاءات_لس_إحصاءات_بلوك_مطابقات": "cpsat_logutils.blocks.ls_stats.LsStatsBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك": "cpsat_logutils.blocks.lns_stats.LnsStatsBlock",
    "كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك_جلب_تيتل": "cpsat_logutils.blocks.lns_stats.LnsStatsBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك_جلب_هيلب": "cpsat_logutils.blocks.lns_stats.LnsStatsBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_لنس_إحصاءات_لنس_إحصاءات_بلوك_مطابقات": "cpsat_logutils.blocks.lns_stats.LnsStatsBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك": "cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock",
    "كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك_جلب_تيتل": "cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك_جلب_هيلب": "cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_وبجيكتيف_باوندس_وبجيكتيف_باوندس_بلوك_مطابقات": "cpsat_logutils.blocks.objective_bounds.ObjectiveBoundsBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك": "cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock",
    "كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك_جلب_تيتل": "cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك_جلب_هيلب": "cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_يمبروفينج_باوندس_يمبروفينج_باوندس_شاريد_بلوك_مطابقات": "cpsat_logutils.blocks.improving_bounds.ImprovingBoundsSharedBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك": "cpsat_logutils.blocks.initial_model.InitialModelBlock",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_تيتل": "cpsat_logutils.blocks.initial_model.InitialModelBlock.get_title",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_موديل_فينجيربرينت": "cpsat_logutils.blocks.initial_model.InitialModelBlock.get_model_fingerprint",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_نوم_فاريابليس": "cpsat_logutils.blocks.initial_model.InitialModelBlock.get_num_variables",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_نوم_كونسترينتس": "cpsat_logutils.blocks.initial_model.InitialModelBlock.get_num_constraints",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_جلب_هيلب": "cpsat_logutils.blocks.initial_model.InitialModelBlock.get_help",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_مطابقات": "cpsat_logutils.blocks.initial_model.InitialModelBlock.matches",
    "كبسات_لوجوتيلس_بلوكس_ينيتيال_موديل_ينيتيال_موديل_بلوك_هل_وبتيميزاتيون": "cpsat_logutils.blocks.initial_model.InitialModelBlock.is_optimization",
}

CPSAT_LOGUTILS_CONSTS = {
}

IMPORT_MODULES = ['cpsat_logutils', 'cpsat_logutils.blocks.clauses_shared', 'cpsat_logutils.blocks.improving_bounds', 'cpsat_logutils.blocks.initial_model', 'cpsat_logutils.blocks.lns_stats', 'cpsat_logutils.blocks.log_block', 'cpsat_logutils.blocks.lp_cut', 'cpsat_logutils.blocks.lp_debug', 'cpsat_logutils.blocks.lp_dimension', 'cpsat_logutils.blocks.lp_pool', 'cpsat_logutils.blocks.lp_stats', 'cpsat_logutils.blocks.ls_stats', 'cpsat_logutils.blocks.objective_bounds', 'cpsat_logutils.blocks.preloading_model', 'cpsat_logutils.blocks.presolve_log', 'cpsat_logutils.blocks.presolve_summary', 'cpsat_logutils.blocks.presolved_model', 'cpsat_logutils.blocks.search_progress', 'cpsat_logutils.blocks.search_stats', 'cpsat_logutils.blocks.sequential_search_progress', 'cpsat_logutils.blocks.solution_repositories', 'cpsat_logutils.blocks.solutions', 'cpsat_logutils.blocks.solver', 'cpsat_logutils.blocks.solver_response', 'cpsat_logutils.blocks.tables', 'cpsat_logutils.blocks.task_timing', 'cpsat_logutils.parser']
IMPORT_CHECK = r"(?<![\w.])(?:cpsat_logutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPSAT_LOGUTILS_HELP = [
    "# cpsat_logutils - مكتبة cpsat_logutils للغة APL",
]

_CPSAT_LOGUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cpsat_logutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPSAT_LOGUTILS_CONSTS:
        return CPSAT_LOGUTILS_CONSTS[word]
    if word in CPSAT_LOGUTILS_FUNCS:
        return CPSAT_LOGUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPSAT_LOGUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPSAT_LOGUTILS_TOKEN.sub(_cpsat_logutils_replace, text)
