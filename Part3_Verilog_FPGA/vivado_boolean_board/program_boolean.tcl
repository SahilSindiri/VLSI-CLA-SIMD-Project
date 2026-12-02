# Usage (board plugged in over USB):  vivado -mode batch -source program_boolean.tcl
set here [file dirname [file normalize [info script]]]
open_hw_manager
connect_hw_server
open_hw_target
set dev [lindex [get_hw_devices xc7s50*] 0]
current_hw_device $dev
set_property PROGRAM.FILE [file join $here boolean_top.bit] $dev
program_hw_devices $dev
puts "PROGRAMMED: $dev"
close_hw_manager
