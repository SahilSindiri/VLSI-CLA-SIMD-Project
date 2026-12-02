`timescale 1ns/1ps
module tb_top4;
    reg        clk = 0;
    reg  [3:0] a = 0, b = 0;
    reg        cin = 0;
    wire [3:0] sq;
    wire       cq4;
    reg  [4:0] exp;
    integer    i, errors = 0, checks = 0;

    top4 dut (.clk(clk), .a(a), .b(b), .cin(cin), .sq(sq), .cq4(cq4));

    always #5 clk = ~clk;

    initial begin
        $dumpfile("tb_top4.vcd");
        $dumpvars(0, tb_top4);
        for (i = 0; i < 514; i = i + 1) begin
            @(negedge clk);
            if (i >= 2) begin
                checks = checks + 1;
                if ({cq4, sq} !== exp) begin
                    errors = errors + 1;
                    $display("ERROR t=%0t got %0d expected %0d", $time, {cq4, sq}, exp);
                end
            end
            exp = a + b + cin;
            {cin, a, b} = (i + 1) % 512;
        end
        $display("top4: %0d checks, %0d errors", checks, errors);
        $finish;
    end
endmodule
