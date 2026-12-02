module simd8 (
    input  [7:0] a,
    input  [7:0] b,
    input        cin,
    input        simd_mode,
    output [7:0] sum,
    output       cout_lo,
    output       cout
);
    wire c4;
    wire cin_hi = c4 & ~simd_mode;

    cla4 cla0 (.a(a[3:0]), .b(b[3:0]), .cin(cin),    .sum(sum[3:0]), .cout(c4));
    cla4 cla1 (.a(a[7:4]), .b(b[7:4]), .cin(cin_hi), .sum(sum[7:4]), .cout(cout));

    assign cout_lo = c4;
endmodule
