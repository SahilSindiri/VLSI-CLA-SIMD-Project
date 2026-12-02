`timescale 1ns/1ps
module dff (
    input      clk,
    input      d,
    output reg q
);
    always @(posedge clk) q <= d;
endmodule

module pg4 (
    input  [3:0] a,
    input  [3:0] b,
    output [3:0] p,
    output [3:0] g
);
    assign p = a ^ b;
    assign g = a & b;
endmodule

module cla (
    input  [3:0] p,
    input  [3:0] g,
    input        c0,
    output [4:1] c
);
    assign c[1] = g[0] | (p[0] & c0);
    assign c[2] = g[1] | (p[1] & g[0]) | (p[1] & p[0] & c0);
    assign c[3] = g[2] | (p[2] & g[1]) | (p[2] & p[1] & g[0]) | (p[2] & p[1] & p[0] & c0);
    assign c[4] = g[3] | (p[3] & g[2]) | (p[3] & p[2] & g[1]) | (p[3] & p[2] & p[1] & g[0])
                | (p[3] & p[2] & p[1] & p[0] & c0);
endmodule

module sum4 (
    input  [3:0] p,
    input  [3:0] c,
    output [3:0] s
);
    assign s = p ^ c;
endmodule

module adder4 (
    input  [3:0] a,
    input  [3:0] b,
    input        c0,
    output [3:0] s,
    output       c4
);
    wire [3:0] p, g;
    wire [4:1] c;

    pg4  u_pg  (.a(a), .b(b), .p(p), .g(g));
    cla  u_cla (.p(p), .g(g), .c0(c0), .c(c));
    sum4 u_sum (.p(p), .c({c[3:1], c0}), .s(s));

    assign c4 = c[4];
endmodule
