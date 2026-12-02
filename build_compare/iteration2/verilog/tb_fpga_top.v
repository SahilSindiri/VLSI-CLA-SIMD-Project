`timescale 1ns/1ps
module tb_fpga_top;
    reg clk = 0, rst = 1, sel_auto = 1, simd_mode = 0;
    reg [3:0] sw_a = 0, sw_b = 0;
    reg sw_cin = 0;
    wire [3:0] led_sum4;
    wire led_cout4, pmod_cout8, pmod_cout_lo, pmod_clk, pmod_trig;
    wire [7:0] pmod_sum8;

    fpga_top #(.DIV_BITS(1)) dut (.clk_in(clk), .rst(rst), .sel_auto(sel_auto), .simd_mode(simd_mode),
        .sw_a(sw_a), .sw_b(sw_b), .sw_cin(sw_cin), .led_sum4(led_sum4), .led_cout4(led_cout4),
        .pmod_sum8(pmod_sum8), .pmod_cout8(pmod_cout8), .pmod_cout_lo(pmod_cout_lo),
        .pmod_clk(pmod_clk), .pmod_trig(pmod_trig));

    always #5 clk = ~clk;

    integer errors = 0, checks = 0;
    reg [8:0] prev2, prev1;
    always @(posedge dut.clk) begin
        if (!rst && checks < 600 && $time > 100) begin
            if ({led_cout4, led_sum4} !== prev2[3:0] + prev2[7:4] + prev2[8]) errors = errors + 1;
            checks = checks + 1;
        end
        prev2 <= prev1;
        prev1 <= dut.cnt;
    end

    initial begin
        $dumpfile("tb_fpga_top.vcd");
        $dumpvars(0, tb_fpga_top);
        #40 rst = 0;
        #12000 simd_mode = 1;
        #4000;
        $display("FPGA top auto-test: %0d checks, %0d errors", checks, errors);
        $finish;
    end
endmodule
