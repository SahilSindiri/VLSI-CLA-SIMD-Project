`timescale 1ns/1ps
module gate (
    input  c4,
    input  mode,
    output cin1
);
    assign cin1 = c4 & ~mode;
endmodule

module simd8_top (
    input  [7:0] a,
    input  [7:0] b,
    input        c0,
    input        mode,
    output [7:0] s,
    output       c4,
    output       c8
);
    wire cin1;

    adder4 lo (.a(a[3:0]), .b(b[3:0]), .c0(c0),   .s(s[3:0]), .c4(c4));
    gate   g  (.c4(c4), .mode(mode), .cin1(cin1));
    adder4 hi (.a(a[7:4]), .b(b[7:4]), .c0(cin1), .s(s[7:4]), .c4(c8));
endmodule
