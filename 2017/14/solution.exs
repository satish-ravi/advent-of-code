input = IO.read(:stdio, :eof)

defmodule KnotHashState do
    defstruct list: [], skip: 0, pos: 0

    def process(l, state) do
        n = length(state.list)
        new_skip = state.skip + 1
        new_pos = rem(state.pos + l + state.skip, n)
        if state.pos + l <= n do
            {prefix, rest} = Enum.split(state.list, state.pos)
            {to_reverse, suffix} = Enum.split(rest, l)
            new_list = prefix ++ Enum.reverse(to_reverse) ++ suffix
            %KnotHashState{list: new_list, skip: new_skip, pos: new_pos}
        else
            front_l = state.pos + l - n
            {rest, back_to_rev} = Enum.split(state.list, state.pos)
            {front_to_rev, middle} = Enum.split(rest, front_l)
            reversed = Enum.reverse(back_to_rev ++ front_to_rev)
            {back_reversed, front_reversed} = Enum.split(reversed, l - front_l)
            new_list = front_reversed ++ middle ++ back_reversed
            %KnotHashState{list: new_list, skip: new_skip, pos: new_pos}
        end
    end
end

defmodule Solution do
    def parse(input) do
        input
    end

    defp process_round(state, lengths) do
        lengths
        |> Enum.reduce(state, &KnotHashState.process/2)
    end

    defp xor(nums) do
        Enum.reduce(nums, 0, &Bitwise.bxor/2)
        |> Integer.to_string(2)
        |> String.pad_leading(8, "0")
    end

    def knot_hash(input) do
        lengths = String.to_charlist(input) ++ [17, 31, 73, 47, 23]
        initial = %KnotHashState{list: Enum.to_list(0..255)}
        state =
            Enum.reduce(1..64, initial, fn _, state ->
               process_round(state, lengths)
            end)
        state.list
        |> Enum.chunk_every(16)
        |> Enum.map(&xor/1)
        |> Enum.join("")
    end

    defp create_grid(input) do
        0..127
        |> Enum.map(fn num ->
            knot_hash("#{input}-#{num}")
            |> String.graphemes()
        end)
    end

    defp grid_at(grid, r, c) do
        if r < 0 or r > 127 or c < 0 or c > 127 do
            nil
        else
            Enum.at(Enum.at(grid, r), c)
        end
    end

    def grid_at(grid, n) do
        {r, c} = deser(n)
        grid_at(grid, r, c)
    end

    defp ser(r, c) do
        r * 128 + c
    end

    defp deser(n) do
        {div(n, 128), rem(n, 128)}
    end

    defp traverse(grid, n, visited) do
        {r, c} = deser(n)
        [{0, 1}, {0, -1}, {1, 0}, {-1, 0}]
        |> Enum.reduce(visited, fn ({dr, dc}, visited) ->
            {nr, nc} = {r + dr, c + dc}
            nn = ser(nr, nc)
            if MapSet.member?(visited, nn) or grid_at(grid, nr, nc) != "1" do
                visited
            else
                traverse(grid, nn, MapSet.put(visited, nn))
            end
        end)
    end

    def part1(input) do
        input
        |> create_grid()
        |> Enum.map(fn row -> row |> Enum.count(fn ch -> ch == "1" end) end)
        |> Enum.sum()
    end

    def part2(input) do
        grid = create_grid(input)
        {_visited, groups} =
            0..128*128-1
            |> Enum.reduce({MapSet.new(), 0}, fn n, {visited, groups} ->
                if MapSet.member?(visited, n) or grid_at(grid, n) != "1" do
                    {visited, groups}
                else
                    {traverse(grid, n, MapSet.put(visited, n)), groups + 1}
                end
            end)
        groups
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
