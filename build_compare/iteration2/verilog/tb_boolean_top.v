`timescale 1ns/1ps
module tb_boolean_top;
    reg         clk = 0;
    reg  [3:0]  btn = 4'b0001;
    reg  [15:0] sw  = 16'h0000;
    wire [15:0] led;
    wire [7:0]  pmod_a, pmod_b;
    integer     errors = 0, checks = 0, i;
    reg  [3:0]  a, b;
    reg         c;

    boolean_top dut (.clk(clk), .btn(btn), .sw(sw), .led(led), .pmod_a(pmod_a), .pmod_b(pmod_b));

    always #5 clk = ~clk;

    task check4(input [3:0] ta, input [3:0] tb, input tc);
        begin
            sw[3:0] = ta; sw[7:4] = tb; sw[8] = tc;
            #1000;
            checks = checks + 1;
            if (led[4:0] !== ta + tb + tc || {pmod_a[6], pmod_a[5:2]} !== ta + tb + tc) begin
                errors = errors + 1;
                $display("PART1 MISMATCH %0d+%0d+%0d -> led %0d", ta, tb, tc, led[4:0]);
            end
        end
    endtask

    task check8(input mode, input [3:0] ta, input [3:0] tb, input tc);
        reg [8:0] exp;
        begin
            sw[14] = mode; sw[3:0] = ta; sw[7:4] = tb; sw[8] = tc;
            #1000;
            exp = mode ? {(ta + tb) & 5'h1f, 4'h0} | ((ta + tb + tc) & 4'hf)
                       : {ta, ta} + {tb, tb} + tc;
            checks = checks + 1;
            if ({led[7], led[15:8]} !== exp || pmod_b !== exp[7:0]) begin
                errors = errors + 1;
                $display("PART2 MISMATCH mode=%0d %h+%h+%0d -> %h", mode, {ta, ta}, {tb, tb}, tc, {led[7], led[15:8]});
            end
        end
    endtask

    initial begin
        #200 btn[0] = 0;
        check4(4'd15, 4'd0, 1'b1);
        check4(4'd7, 4'd8, 1'b1);
        check4(4'd15, 4'd15, 1'b1);
        check4(4'd5, 4'd10, 1'b0);
        check4(4'd3, 4'd1, 1'b0);
        for (i = 0; i < 40; i = i + 1) begin
            {a, b, c} = $random;
            check4(a, b, c);
        end
        check8(1'b0, 4'hF, 4'h0, 1'b1);
        check8(1'b1, 4'hF, 4'h0, 1'b1);
        check8(1'b0, 4'h8, 4'h8, 1'b1);
        check8(1'b1, 4'h8, 4'h8, 1'b1);
        $display("BOOLEAN_TOP test: %0d checks, %0d errors", checks, errors);
        $finish;
    end
endmodule
