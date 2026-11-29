input = IO.read(:stdio, :eof)

defmodule State do
    defstruct list: [], skip: 0, pos: 0

    def process(l, state) do
        n = length(state.list)
        new_skip = state.skip + 1
        new_pos = rem(state.pos + l + state.skip, n)
        if state.pos + l <= n do
            {prefix, rest} = Enum.split(state.list, state.pos)
            {to_reverse, suffix} = Enum.split(rest, l)
            new_list = prefix ++ Enum.reverse(to_reverse) ++ suffix
            %State{list: new_list, skip: new_skip, pos: new_pos}
        else
            front_l = state.pos + l - n
            {rest, back_to_rev} = Enum.split(state.list, state.pos)
            {front_to_rev, middle} = Enum.split(rest, front_l)
            reversed = Enum.reverse(back_to_rev ++ front_to_rev)
            {back_reversed, front_reversed} = Enum.split(reversed, l - front_l)
            new_list = front_reversed ++ middle ++ back_reversed
            %State{list: new_list, skip: new_skip, pos: new_pos}
        end
    end
end

defmodule Solution do
    def parse(input) do
        input
    end

    defp process_round(state, lengths) do
        lengths
        |> Enum.reduce(state, &State.process/2)
    end

    def part1(input) do
        initial = %State{list: Enum.to_list(0..255)}
        state = process_round(
            initial,
            input
            |> String.split(",")
            |> Enum.map(&String.to_integer/1)
        )
        Enum.at(state.list, 0) * Enum.at(state.list, 1)
    end

    defp xor(nums) do
        Enum.reduce(nums, 0, &Bitwise.bxor/2)
        |> Integer.to_string(16)
        |> String.downcase()
        |> String.pad_leading(2, "0")
    end

    def part2(input) do
        lengths = String.to_charlist(input) ++ [17, 31, 73, 47, 23]
        initial = %State{list: Enum.to_list(0..255)}
        state =
            Enum.reduce(1..64, initial, fn _, state ->
               process_round(state, lengths)
            end)
        state.list
        |> Enum.chunk_every(16)
        |> Enum.map(&xor/1)
        |> Enum.join("")
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
