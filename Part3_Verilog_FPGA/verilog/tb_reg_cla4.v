`timescale 1ns/1ps
module tb_reg_cla4;
    reg        clk = 0;
    reg  [3:0] a, b;
    reg        cin;
    wire [3:0] sum_q;
    wire       cout_q;

    reg_cla4 dut (.clk(clk), .a(a), .b(b), .cin(cin), .sum_q(sum_q), .cout_q(cout_q));

    always #5 clk = ~clk;

    initial begin
        $dumpfile("tb_reg_cla4.vcd");
        $dumpvars(0, tb_reg_cla4);
        {a, b, cin} = 0;
        @(negedge clk) {a, b, cin} = {4'd15, 4'd5, 1'b0};
        @(negedge clk) {a, b, cin} = {4'd6, 4'd11, 1'b0};
        @(negedge clk) {a, b, cin} = {4'd15, 4'd0, 1'b1};
        @(negedge clk) {a, b, cin} = {4'd7, 4'd8, 1'b1};
        @(negedge clk) {a, b, cin} = {4'd15, 4'd15, 1'b1};
        @(negedge clk) {a, b, cin} = {4'd3, 4'd12, 1'b0};
        repeat (3) @(negedge clk);
        $finish;
    end
endmodule
