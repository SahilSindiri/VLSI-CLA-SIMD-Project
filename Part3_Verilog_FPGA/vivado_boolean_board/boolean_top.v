module boolean_top (
    input         clk,
    input  [3:0]  btn,
    input  [15:0] sw,
    output [15:0] led,
    output [7:0]  pmod_a,
    output [7:0]  pmod_b
);
    wire [3:0] sum4;
    wire       cout4, cout8, cout_lo, sclk, trig;
    wire [7:0] sum8;

    fpga_top #(.DIV_BITS(4)) u_top (
        .clk_in(clk), .rst(btn[0]), .sel_auto(sw[15]), .simd_mode(sw[14]),
        .sw_a(sw[3:0]), .sw_b(sw[7:4]), .sw_cin(sw[8]),
        .led_sum4(sum4), .led_cout4(cout4),
        .pmod_sum8(sum8), .pmod_cout8(cout8), .pmod_cout_lo(cout_lo),
        .pmod_clk(sclk), .pmod_trig(trig));

    assign led[3:0]  = sum4;
    assign led[4]    = cout4;
    assign led[5]    = sw[14];
    assign led[6]    = cout_lo;
    assign led[7]    = cout8;
    assign led[15:8] = sum8;

    assign pmod_a = {cout_lo, cout4, sum4[3], sum4[2], sum4[1], sum4[0], trig, sclk};
    assign pmod_b = sum8;
endmodule
