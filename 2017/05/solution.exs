input = IO.read(:stdio, :eof)

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\n", trim: true)
        |> Enum.map(&String.to_integer/1)
        |> List.to_tuple()
    end

    defp run(offsets, cur, n, count, modifier) when cur >= 0 and cur < n do
        jump = elem(offsets, cur)
        new_cur = cur + jump
        offsets = put_elem(offsets, cur, modifier.(jump))
        run(offsets, new_cur, n, count + 1, modifier)
    end

    defp run(_offsets, _cur, _n, count, _modifier), do: count

    def part1(offsets) do
        run(offsets, 0, tuple_size(offsets), 0, fn x -> x + 1 end)
    end

    def part2(offsets) do
        run(offsets, 0, tuple_size(offsets), 0, fn x ->
            if x >= 3 do
                x - 1
            else
                x + 1
            end
        end)
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
