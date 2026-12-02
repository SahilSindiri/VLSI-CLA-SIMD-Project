`timescale 1ns/1ps
module top4 (
    input        clk,
    input  [3:0] a,
    input  [3:0] b,
    input        cin,
    output [3:0] sq,
    output       cq4
);
    wire [3:0] aq, bq, s;
    wire       ciq, c4;

    dff fa [3:0] (.clk(clk), .d(a),   .q(aq));
    dff fb [3:0] (.clk(clk), .d(b),   .q(bq));
    dff fci      (.clk(clk), .d(cin), .q(ciq));

    adder4 u_add (.a(aq), .b(bq), .c0(ciq), .s(s), .c4(c4));

    dff fs [3:0] (.clk(clk), .d(s),   .q(sq));
    dff fc       (.clk(clk), .d(c4),  .q(cq4));
endmodule
