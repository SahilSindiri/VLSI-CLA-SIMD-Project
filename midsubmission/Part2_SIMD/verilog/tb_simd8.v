`timescale 1ns/1ps
module tb_simd8;
    reg  [7:0] a, b;
    reg        cin, mode;
    wire [7:0] sum;
    wire       cout_lo, cout;
    reg  [8:0] exp8;
    reg  [4:0] exp_lo, exp_hi;
    integer    i, errors, n;

    wire [7:0] sum_base;
    wire       cout_base;
    reg  [17:0] v;
    integer    nx;

    simd8 dut (.a(a), .b(b), .cin(cin), .simd_mode(mode), .sum(sum), .cout_lo(cout_lo), .cout(cout));
    base8 ref (.a(a), .b(b), .cin(cin), .sum(sum_base), .cout(cout_base));

    task apply(input [7:0] ta, input [7:0] tb, input tc, input tm);
        begin
            a = ta; b = tb; cin = tc; mode = tm;
            #10;
            n = n + 1;
            exp8   = ta + tb + tc;
            exp_lo = ta[3:0] + tb[3:0] + tc;
            exp_hi = ta[7:4] + tb[7:4];
            if (tm == 1'b0 && {cout, sum} !== exp8) begin
                errors = errors + 1;
                $display("MODE0 MISMATCH %h+%h+%b = %h", ta, tb, tc, {cout, sum});
            end
            if (tm == 1'b1 && ({cout_lo, sum[3:0]} !== exp_lo || {cout, sum[7:4]} !== exp_hi)) begin
                errors = errors + 1;
                $display("MODE1 MISMATCH %h+%h+%b = %h", ta, tb, tc, {cout, sum});
            end
        end
    endtask

    initial begin
        $dumpfile("tb_simd8.vcd");
        $dumpvars(0, tb_simd8);
        errors = 0; n = 0;
        apply(8'h00, 8'h00, 0, 0);
        apply(8'h0F, 8'h01, 0, 0);
        apply(8'h0F, 8'h01, 0, 1);
        apply(8'hFF, 8'h00, 1, 0);
        apply(8'hFF, 8'h00, 1, 1);
        apply(8'h37, 8'h29, 0, 0);
        apply(8'h37, 8'h29, 0, 1);
        apply(8'h88, 8'h88, 1, 0);
        apply(8'h88, 8'h88, 1, 1);
        apply(8'hA5, 8'h5A, 1, 0);
        apply(8'hA5, 8'h5A, 1, 1);
        $display("SIMD8 directed test: %0d vectors, %0d errors", n, errors);
        $dumpoff;
        nx = 0;
        for (i = 0; i < 262144; i = i + 1) begin
            v = i;
            apply(v[7:0], v[15:8], v[16], v[17]);
            if (v[17] == 1'b0 && {cout_base, sum_base} !== {cout, sum}) errors = errors + 1;
            nx = nx + 1;
        end
        $display("SIMD8 exhaustive test: %0d vectors (all a, b, cin, mode; baseline compared in mode 0), %0d errors total",
                 nx, errors);
        $finish;
    end
endmodule
