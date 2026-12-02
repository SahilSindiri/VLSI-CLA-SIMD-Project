`timescale 1ns/1ps
module tb_simd8_top;
    reg  [7:0] a, b;
    reg        c0, mode;
    wire [7:0] s;
    wire       c4, c8;
    reg  [8:0] exp;
    reg  [4:0] lo, hi;
    integer    i, errors = 0, checks = 0;

    simd8_top dut (.a(a), .b(b), .c0(c0), .mode(mode), .s(s), .c4(c4), .c8(c8));

    task check;
        begin
            lo = a[3:0] + b[3:0] + c0;
            hi = a[7:4] + b[7:4] + (mode ? 1'b0 : lo[4]);
            exp = {hi, lo[3:0]};
            checks = checks + 1;
            if ({c8, s} !== exp || c4 !== lo[4]) begin
                errors = errors + 1;
                $display("ERROR mode=%b a=%h b=%h c0=%b got c8=%b s=%h c4=%b", mode, a, b, c0, c8, s, c4);
            end
        end
    endtask

    initial begin
        $dumpfile("tb_simd8_top.vcd");
        $dumpvars(0, tb_simd8_top);
        for (i = 0; i < 12; i = i + 1) begin
            case (i % 6)
                0: {a, b, c0} = {8'h0F, 8'h01, 1'b0};
                1: {a, b, c0} = {8'h37, 8'h29, 1'b0};
                2: {a, b, c0} = {8'hFF, 8'h00, 1'b1};
                3: {a, b, c0} = {8'h88, 8'h88, 1'b1};
                4: {a, b, c0} = {8'hA5, 8'h5A, 1'b0};
                5: {a, b, c0} = {8'hFF, 8'hFF, 1'b1};
            endcase
            mode = i / 6;
            #10 check;
        end
        $dumpoff;
        for (i = 0; i < 262144; i = i + 1) begin
            {mode, c0, a, b} = i;
            #1 check;
        end
        $display("simd8_top: %0d checks, %0d errors", checks, errors);
        $finish;
    end
endmodule
