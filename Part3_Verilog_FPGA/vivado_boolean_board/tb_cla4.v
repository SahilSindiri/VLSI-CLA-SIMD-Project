`timescale 1ns/1ps
module tb_cla4;
    reg  [3:0] a, b;
    reg        cin;
    wire [3:0] sum;
    wire       cout;
    integer    i, errors;

    cla4 dut (.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));

    initial begin
        $dumpfile("tb_cla4.vcd");
        $dumpvars(0, tb_cla4);
        errors = 0;
        for (i = 0; i < 512; i = i + 1) begin
            {cin, a, b} = i;
            #5;
            if ({cout, sum} !== a + b + cin) begin
                errors = errors + 1;
                $display("MISMATCH a=%0d b=%0d cin=%0d -> %0d", a, b, cin, {cout, sum});
            end
        end
        $display("CLA4 exhaustive test: %0d vectors, %0d errors", i, errors);
        $finish;
    end
endmodule
