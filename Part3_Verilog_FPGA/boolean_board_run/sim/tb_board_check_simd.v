`timescale 1ns / 1ps
// Self-checking test of the SIMD design that was programmed on the Boolean board
// (SIMD.v + top_simd_scope.v, unchanged). Written for the final report, Part III Q2.
//  1. simd_cla_8bit_comb: all 2^18 combinations of a, b, cin, simd_mode against the
//     arithmetic reference (8-bit sum in mode 0, two independent nibbles in mode 1).
//  2. top_simd_scope (HOLD_BITS and debounce shortened for simulation): in scope mode,
//     the number of clock edges from the sync edge to the sum edge (expected 2),
//     the board vectors of the photos, and the cin / mode push-button toggles.
module tb_board_check_simd;
    integer errors = 0, checks = 0;

    // ---------------------------------------------------------------- 1. combinational core
    reg  [7:0] a, b;
    reg        cin, mode;
    wire [7:0] s;
    wire       col, co;
    simd_cla_8bit_comb core (.a(a), .b(b), .cin(cin), .simd_mode(mode),
                             .sum_out(s), .cout_low(col), .cout(co));
    integer i;
    reg [8:0] ref8;
    reg [4:0] lo, hi;
    initial begin
        for (i = 0; i < (1 << 18); i = i + 1) begin
            {mode, cin, a, b} = i[17:0];
            #1;
            lo = a[3:0] + b[3:0] + cin;
            if (mode == 1'b0) begin
                ref8 = a + b + cin;
                if ({co, s} !== ref8 || col !== lo[4]) errors = errors + 1;
            end else begin
                hi = a[7:4] + b[7:4];
                if ({co, s[7:4]} !== hi || {col, s[3:0]} !== lo) errors = errors + 1;
            end
            checks = checks + 1;
        end
        $display("SIMD core exhaustive: %0d vectors, %0d errors", checks, errors);
    end

    // ---------------------------------------------------------------- 2. board top level
    reg        clk = 0;
    reg [15:0] sw = 0;
    reg [3:0]  btn = 0;
    wire [15:0] led;
    wire pb1, pb2, pb3, pb4, pb7, pb8, pb9, pb10, pa1, pa2, pa3, pa4;
    top_simd_scope #(.HOLD_BITS(5)) top (.clk(clk), .sw(sw), .btn(btn), .led(led),
        .pb1(pb1), .pb2(pb2), .pb3(pb3), .pb4(pb4), .pb7(pb7), .pb8(pb8), .pb9(pb9), .pb10(pb10),
        .pa1(pa1), .pa2(pa2), .pa3(pa3), .pa4(pa4));
    defparam top.u_cin.DEB_BITS  = 3;
    defparam top.u_mode.DEB_BITS = 3;
    defparam top.u_hold.DEB_BITS = 3;
    always #5 clk = ~clk;                      // 100 MHz, as on the board

    wire [7:0] pmod_sum = {pa1, pb10, pb9, pb8, pb7, pb4, pb3, pb2};
    integer t_sync, lat_edges, top_err = 0, top_chk = 0;


    initial begin                                  // waveform window for the report (first board vector)
        $dumpfile("board_simd.vcd");
        $dumpvars(0, clk, sw, top.pb1, top.cin_s, top.mode_s, top.a, top.b, top.u_simd.a_q, top.u_simd.b_q,
                  top.u_simd.sum_comb, top.sum, top.cout_low, top.cout);
        $dumpoff;
        #3000000 $dumpon;
        #1400 $dumpoff;
    end

    task press(input integer k);               // push button k for 30 clocks
        begin btn[k] = 1; repeat (30) @(posedge clk); btn[k] = 0; repeat (30) @(posedge clk); end
    endtask

    task expect_vec(input [7:0] va, input [7:0] vb, input vcin, input vmode, input [9:0] exp_out,
                    input [80*8-1:0] name);
        begin
            sw = {vb, va};
            // wait for a rising sync edge, then count clock edges until the PMOD sum settles
            @(posedge pb1); t_sync = $time; lat_edges = 0;
            while ({pa3, pa2, pmod_sum} !== exp_out) begin @(posedge clk); #1; lat_edges = lat_edges + 1; end
            top_chk = top_chk + 1;
            if (lat_edges != 2 || {pa3, pa2} !== exp_out[9:8] || led[7:0] !== exp_out[7:0] ||
                led[10] !== vcin || led[11] !== vmode) top_err = top_err + 1;
            $display("  %0s: a=0x%h b=0x%h cin=%0d mode=%0d -> sum=0x%h cout_low=%b cout=%b, latency %0d clock edges (%0d ns)",
                     name, va, vb, led[10], led[11], pmod_sum, pa2, pa3, lat_edges, lat_edges * 10);
        end
    endtask

    initial begin
        btn[0] = 1; repeat (5) @(posedge clk); btn[0] = 0;   // reset
        #3000000;                                           // let part 1 finish first (time is free here)
        $display("Board top level (scope mode, sync on PmodB pin 1):");
        // photo 2: mode 0, a = 0x06 (SW2, SW1), b = 0x11 (SW12, SW8)
        expect_vec(8'h06, 8'h11, 0, 0, {2'b00, 8'h17}, "mode 0 (photo 2)");
        press(2);                                           // simd_mode -> 1
        expect_vec(8'h08, 8'h01, 0, 1, {2'b00, 8'h09}, "mode 1, cin 0 (photo 3)");
        press(1);                                           // cin -> 1
        expect_vec(8'h08, 8'h01, 1, 1, {2'b00, 8'h0A}, "mode 1, cin 1");
        expect_vec(8'hFF, 8'h00, 1, 1, {2'b01, 8'hF0}, "mode 1, cin 1, carry blocked");
        press(2);                                           // back to mode 0
        expect_vec(8'hFF, 8'h00, 1, 0, {2'b11, 8'h00}, "mode 0, cin 1, carry through");
        $display("Board top level: %0d checks, %0d errors", top_chk, top_err);
        $display("TOTAL: %0d errors", errors + top_err);
        $finish;
    end
endmodule
