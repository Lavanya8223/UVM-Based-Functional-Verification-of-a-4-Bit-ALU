onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -noupdate /alu_uvm_tb/alu_vif/clk
add wave -noupdate /alu_uvm_tb/alu_vif/A
add wave -noupdate /alu_uvm_tb/alu_vif/B
add wave -noupdate /alu_uvm_tb/alu_vif/sel
add wave -noupdate /alu_uvm_tb/alu_vif/cin
add wave -noupdate /alu_uvm_tb/alu_vif/out
add wave -noupdate /alu_uvm_tb/alu_vif/cout
add wave -noupdate /alu_uvm_tb/alu_vif/zero
add wave -noupdate /alu_uvm_tb/dut/A
add wave -noupdate /alu_uvm_tb/dut/B
add wave -noupdate /alu_uvm_tb/dut/sel
add wave -noupdate /alu_uvm_tb/dut/cin
add wave -noupdate /alu_uvm_tb/dut/out
add wave -noupdate /alu_uvm_tb/dut/cout
add wave -noupdate /alu_uvm_tb/dut/zero
TreeUpdate [SetDefaultTree]
WaveRestoreCursors {{Cursor 1} {0 ps} 0}
quietly wave cursor active 0
configure wave -namecolwidth 150
configure wave -valuecolwidth 100
configure wave -justifyvalue left
configure wave -signalnamewidth 0
configure wave -snapdistance 10
configure wave -datasetprefix 0
configure wave -rowmargin 4
configure wave -childrowmargin 2
configure wave -gridoffset 0
configure wave -gridperiod 1
configure wave -griddelta 40
configure wave -timeline 0
configure wave -timelineunits ps
update
WaveRestoreZoom {0 ps} {4079271 ps}
