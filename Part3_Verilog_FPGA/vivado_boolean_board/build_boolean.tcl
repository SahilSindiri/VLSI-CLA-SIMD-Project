# Usage (from this folder):  vivado -mode batch -source build_boolean.tcl
# Follows the course flow: project -> behavioural simulation -> synthesis ->
# implementation -> post-implementation timing simulation -> bitstream.
set here [file dirname [file normalize [info script]]]
set out  [file join $here vivado_boolean]

create_project -force boolean_cla $out -part xc7s50csga324-1
set_property target_language Verilog [current_project]
set_property simulator_language Verilog [current_project]

add_files [list \
    [file join $here cla4.v] [file join $here simd8.v] [file join $here reg_cla4.v] \
    [file join $here fpga_top.v] [file join $here boolean_top.v]]
add_files -fileset constrs_1 [file join $here boolean_top.xdc]
set_property top boolean_top [current_fileset]

add_files -fileset sim_1 [list \
    [file join $here tb_boolean_top.v] [file join $here tb_cla4.v] [file join $here tb_simd8.v] \
    [file join $here base8.v]]
set_property top tb_boolean_top [get_filesets sim_1]
set_property -name {xsim.simulate.runtime} -value {all} -objects [get_filesets sim_1]
update_compile_order -fileset sources_1
update_compile_order -fileset sim_1

launch_simulation -mode behavioral
close_sim

launch_runs synth_1 -jobs 8
wait_on_run synth_1
if {[get_property PROGRESS [get_runs synth_1]] != "100%"} { error "synthesis failed" }

launch_runs impl_1 -to_step write_bitstream -jobs 8
wait_on_run impl_1
if {[get_property PROGRESS [get_runs impl_1]] != "100%"} { error "implementation failed" }

open_run impl_1
report_utilization    -file [file join $here report_utilization.txt]
report_timing_summary -file [file join $here report_timing.txt]
report_io             -file [file join $here report_io.txt]

launch_simulation -mode post-implementation -type timing
close_sim

foreach {mode name} {behav behavioral impl/timing timing} {
    set logs [glob -nocomplain [file join $out boolean_cla.sim sim_1 $mode xsim simulate.log]]
    if {[llength $logs]} { file copy -force [lindex $logs 0] [file join $here sim_${name}.log] }
}
file copy -force [glob [file join $out boolean_cla.runs impl_1 *.bit]] [file join $here boolean_top.bit]
puts "BITSTREAM: [file join $here boolean_top.bit]"
