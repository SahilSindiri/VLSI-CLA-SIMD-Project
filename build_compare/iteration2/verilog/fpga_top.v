module fpga_top #(
    parameter DIV_BITS = 4
) (
    input        clk_in,
    input        rst,
    input        sel_auto,
    input        simd_mode,
    input  [3:0] sw_a,
    input  [3:0] sw_b,
    input        sw_cin,
    output [3:0] led_sum4,
    output       led_cout4,
    output [7:0] pmod_sum8,
    output       pmod_cout8,
    output       pmod_cout_lo,
    output       pmod_clk,
    output       pmod_trig
);
    reg [DIV_BITS-1:0] div;
    always @(posedge clk_in or posedge rst)
        if (rst) div <= 0;
        else     div <= div + 1'b1;
    wire clk = div[DIV_BITS-1];

    reg [8:0]  cnt;
    reg [15:0] lfsr;
    always @(posedge clk or posedge rst)
        if (rst) begin
            cnt  <= 9'd0;
            lfsr <= 16'hACE1;
        end else begin
            cnt  <= cnt + 1'b1;
            lfsr <= {lfsr[14:0], lfsr[15] ^ lfsr[13] ^ lfsr[12] ^ lfsr[10]};
        end

    wire [3:0] a4   = sel_auto ? cnt[3:0] : sw_a;
    wire [3:0] b4   = sel_auto ? cnt[7:4] : sw_b;
    wire       cin4 = sel_auto ? cnt[8]   : sw_cin;

    reg_cla4 u_part1 (.clk(clk), .a(a4), .b(b4), .cin(cin4), .sum_q(led_sum4), .cout_q(led_cout4));

    wire [7:0] a8 = sel_auto ? lfsr[7:0]  : {sw_a, sw_a};
    wire [7:0] b8 = sel_auto ? lfsr[15:8] : {sw_b, sw_b};
    reg  [7:0] a8_q, b8_q;
    reg        c8_q;
    wire [7:0] s8;
    wire       co8, co_lo;
    reg  [7:0] s8_q;
    reg        co8_q, co_lo_q;

    simd8 u_part2 (.a(a8_q), .b(b8_q), .cin(c8_q), .simd_mode(simd_mode), .sum(s8),
                   .cout_lo(co_lo), .cout(co8));

    always @(posedge clk) begin
        a8_q    <= a8;
        b8_q    <= b8;
        c8_q    <= cin4;
        s8_q    <= s8;
        co8_q   <= co8;
        co_lo_q <= co_lo;
    end

    assign pmod_sum8    = s8_q;
    assign pmod_cout8   = co8_q;
    assign pmod_cout_lo = co_lo_q;
    assign pmod_clk     = clk;
    assign pmod_trig    = (cnt == 9'd0);
endmodule
