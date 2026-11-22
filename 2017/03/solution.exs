input = IO.read(:stdio, :eof)

defmodule Solution do
    @dirs [
        {0, 1},   # right
        {-1, 0},  # up
        {0, -1},  # left
        {1, 0}    # down
    ]

    @neighbors [
        {-1, -1}, {-1, 0}, {-1, 1},
        {0, -1},            {0, 1},
        {1, -1},   {1, 0},  {1, 1}
    ]

    def parse(input) do
        input
        |> String.trim()
        |> String.to_integer()
    end

    def next_odd_sqrt(x) do
        root =
            x
            |> :math.sqrt()
            |> Float.ceil()
            |> trunc()

        if rem(root, 2) == 0, do: root + 1, else: root
    end

    def part1(num) do
        next_odd = next_odd_sqrt(num)
        idx = div(next_odd, 2)

        br = next_odd * next_odd
        bl = br - next_odd + 1
        tl = bl - next_odd + 1
        tr = tl - next_odd + 1

        cond do
            num >= bl -> idx + abs(num - (br - idx))
            num >= tl -> idx + abs(num - (bl - idx))
            num >= tr -> idx + abs(num - (tl - idx))
            true -> idx + abs(num - (tr - idx))
        end
    end

    def part2(num) do
        grid = %{{0, 0} => 1}

        loop(num, grid, 0, 1, 1)
    end

    def loop(num, grid, r, c, d) do
        value =
            @neighbors
            |> Enum.map(fn {dr, dc} ->
                Map.get(grid, {r + dr, c + dc}, 0)
            end)
            |> Enum.sum()

        if value > num do
            value
        else
            grid = Map.put(grid, {r, c}, value)

            d =
                if should_turn?(r, c, d) do
                    rem(d + 1, length(@dirs))
                else
                    d
                end

            {dr, dc} = Enum.at(@dirs, d)

            loop(num, grid, r + dr, c + dc, d)
        end
    end

    def should_turn?(r, c, d) do
        case d do
            0 -> c == r + 1
            1 -> -r == c
            2 -> r == c
            3 -> r == -c
        end
    end
end

num = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(num)}")
IO.puts("Part 2: #{Solution.part2(num)}")
