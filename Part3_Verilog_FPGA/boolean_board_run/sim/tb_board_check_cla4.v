`timescale 1ns / 1ps
// Self-checking test of the 4-bit CLA design for the Boolean board
// (4-BitCLA.v + top_cla4_scope.v, unchanged). Written for the final report, Part III Q2.
//  1. cla_4bit_comb: all 2^9 = 512 combinations of a, b, cin against a + b + cin.
//  2. top_cla4_scope_direct (HOLD_BITS shortened): latency from the sync edge to the
//     sum edge in scope mode (expected 2 clock edges) and the LED value in hold mode.
module tb_board_check_cla4;
    integer errors = 0, checks = 0, i;
    reg  [3:0] a, b;
    reg        cin;
    wire [3:0] s;
    wire       co;
    cla_4bit_comb core (.a(a), .b(b), .cin(cin), .sum_out(s), .cout(co));
    initial begin
        for (i = 0; i < 512; i = i + 1) begin
            {cin, a, b} = i[8:0];
            #1;
            if ({co, s} !== a + b + cin) errors = errors + 1;
            checks = checks + 1;
        end
        $display("CLA4 core exhaustive: %0d vectors, %0d errors", checks, errors);
    end

    reg        clk = 0;
    reg [15:0] sw = 0;
    reg [3:0]  btn = 0;
    wire [15:0] led;
    wire p1, p2, p3, p4, p7, p8, p9;
    top_cla4_scope_direct #(.HOLD_BITS(5)) top (.clk(clk), .sw(sw), .btn(btn), .led(led),
        .p1(p1), .p2(p2), .p3(p3), .p4(p4), .p7(p7), .p8(p8), .p9(p9));
    always #5 clk = ~clk;

    integer lat, top_err = 0, top_chk = 0, k;
    reg [4:0] expv;
    initial begin
        btn[0] = 1; repeat (3) @(posedge clk); btn[0] = 0;
        #10000;
        $display("Board top level (scope mode, sync on PmodB pin 1):");
        for (k = 0; k < 6; k = k + 1) begin
            case (k)
                0: sw = {7'b0, 1'b0, 4'd4, 4'd3};    // 3 + 4 + 0
                1: sw = {7'b0, 1'b1, 4'd0, 4'd15};   // 15 + 0 + 1
                2: sw = {7'b0, 1'b0, 4'd8, 4'd7};    // 7 + 8 + 0
                3: sw = {7'b0, 1'b0, 4'd9, 4'd9};    // 9 + 9 + 0
                4: sw = {7'b0, 1'b1, 4'd15, 4'd15};  // 15 + 15 + 1
                5: sw = {7'b0, 1'b1, 4'd0, 4'd0};    // 0 + 0 + 1
            endcase
            expv = sw[3:0] + sw[7:4] + sw[8];
            @(posedge p1); lat = 0;
            while ({p8, p7, p4, p3, p2} !== expv) begin @(posedge clk); #1; lat = lat + 1; end
            top_chk = top_chk + 1;
            if (lat != 2) top_err = top_err + 1;
            $display("  %0d + %0d + %0d -> {cout,sum} = %0d, latency %0d clock edges (%0d ns)",
                     sw[3:0], sw[7:4], sw[8], {p8, p7, p4, p3, p2}, lat, lat * 10);
        end
        sw[15] = 1; sw[8:0] = {1'b1, 4'd7, 4'd9};    // hold mode: 9 + 7 + 1 = 17
        repeat (4) @(posedge clk); #1;
        top_chk = top_chk + 1;
        if (led[4:0] !== 5'd17) top_err = top_err + 1;
        $display("  hold mode: LED[4:0] = %0d (expected 17)", led[4:0]);
        $display("Board top level: %0d checks, %0d errors", top_chk, top_err);
        $display("TOTAL: %0d errors", errors + top_err);
        $finish;
    end
endmodule
