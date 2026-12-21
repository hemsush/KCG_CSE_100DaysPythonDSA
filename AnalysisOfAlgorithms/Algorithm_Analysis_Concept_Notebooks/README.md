# Algorithm Analysis: 41 concept notebooks with Python

Read the numbered notebooks in order. Each notebook runs independently, includes the original concept theory, one worked Python demonstration with saved output, an explanation of what is measured, and analysis checkpoints. Only Python 3.8+ and its standard library are required.

These are focused companion notebooks to the theory book, not 41 full-length textbooks. Some demonstrate deterministic cost models; others implement the procedure. Counters, assertions, traces and benchmarks are labelled accordingly. Timings are illustrative and environment-dependent. All code cells were executed independently before delivery; embedded correctness assertions passed.

## Reading order

1. 1_What_is_an_algorithm.ipynb — A complete search contract
2. 2_Correctness_comes_before_efficiency.ipynb — Check an invariant while finding a maximum
3. 3_Why_measure_growth_rather_than_seconds_alone.ipynb — Compare deterministic work counts
4. 4_What_exactly_is_input_size.ipynb — Numeric value versus representation length
5. 5_Cost_models_what_counts_as_one_step.ipynb — One comparison may inspect many characters
6. 6_Exact_counts_and_running_time_functions.ipynb — Count maximum-search comparisons
7. 7_Constants_dominant_terms_and_what_simplification_means.ipynb — Normalise by the dominant term
8. 8_Logarithms_without_fear.ipynb — Trace repeated halving
9. 9_Growth_families_and_scale.ipynb — Compare growth expressions
10. 10_Big_O_an_asymptotic_upper_bound.ipynb — A concrete upper-bound witness
11. 11_Big_Omega_Big_Theta_little_o_and_little_omega.ipynb — Compare ratios for tight and strict growth
12. 12_Best_case_worst_case_and_average_case.ipynb — Best, worst and a specified average
13. 13_Adding_work_consecutive_phases_and_branches.ipynb — Sequential work adds
14. 14_One_loop_count_progress_not_visual_appearance.ipynb — Compare additive and multiplicative progress
15. 15_Independent_nested_loops.ipynb — Independent dimensions multiply
16. 16_Dependent_nested_loops_triangular_work.ipynb — Triangular work
17. 17_Nested_loops_that_are_not_quadratic.ipynb — Geometric nested work
18. 18_Harmonic_sums_and_other_useful_totals.ipynb — Harmonic work
19. 19_Two_pointers_and_shared_progress.ipynb — Two pointers with a movement counter
20. 20_More_than_one_input_variable.ipynb — Keep n and m distinct
21. 21_Space_complexity_what_memory_are_we_measuring.ipynb — Fixed working state versus an output list
22. 22_In_place_processing_and_memory_lifetime.ipynb — In-place reversal
23. 23_Recursion_depth_versus_number_of_calls.ipynb — Total calls versus active depth
24. 24_Recurrence_relations_write_the_work_equation.ipynb — Turn a recurrence into a counted model
25. 25_Expanding_simple_recurrences.ipynb — Expand halving recurrences iteratively
26. 26_Recursion_trees_see_work_by_level.ipynb — Display recursion-tree levels
27. 27_The_Master_theorem_with_its_limits.ipynb — Compare three Master-theorem examples
28. 28_Substitution_verify_a_proposed_bound.ipynb — Separate a checked instance from an induction proof
29. 29_Memoization_and_dynamic_programming_analysis.ipynb — Memoization eliminates repeated state computation
30. 30_Amortized_analysis_cost_over_a_sequence.ipynb — Model doubling-array append costs
31. 31_Expected_analysis_and_randomized_procedures.ipynb — Expected search cost over random target positions
32. 32_Lower_bounds_and_limits_of_a_computation_model.ipynb — Meet the maximum-comparison lower bound
33. 33_Output_size_and_preprocessing.ipynb — Prefix sums pay once for repeated range queries
34. 34_Hidden_costs_in_Python_like_data_operations.ipynb — Count copying hidden inside recursive-looking slicing
35. 35_Worked_case_study_linear_versus_binary_search.ipynb — Compare search inspection counts
36. 36_Worked_case_study_merge_sort_and_quicksort.ipynb — Merge sort with comparison counting
37. 37_Time_space_tradeoffs_and_engineering_judgement.ipynb — Spend memory to avoid repeated membership scans
38. 38_Benchmarking_without_confusing_it_with_a_proof.ipynb — A small reproducible benchmark harness
39. 39_Common_misconceptions_corrected.ipynb — One misconception tested in two structures
40. 40_A_repeatable_analysis_checklist.ipynb — Apply the full analysis checklist
41. 41_Final_reference_and_learning_milestones.ipynb — A final work-count comparison
