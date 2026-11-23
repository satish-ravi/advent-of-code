input = IO.read(:stdio, :eof)

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\t", trim: true)
        |> Enum.map(&String.to_integer/1)
    end

    defp mod(x, n) do
        rem(rem(x, n) + n, n)
    end

    defp run(blocks, seen, count) do
        val = Map.get(seen, blocks)
        if val != nil do
            {count, count - val}
        else
            seen = Map.put(seen, blocks, count)
            {max_value, max_index} =
                blocks
                |> Enum.with_index()
                |> Enum.max_by(fn {value, _index} -> value end)
            size = length(blocks)
            floor_val = div(max_value, size)
            extra = rem(max_value, size)
            new_blocks =
                blocks
                |> Enum.with_index()
                |> Enum.map(fn {value, index} ->
                    offset = mod(index - max_index - 1, size)

                    if index == max_index do
                        floor_val
                    else
                        if offset < extra do
                            floor_val + 1 + value
                        else
                            floor_val + value
                        end
                    end
                end)
            run(new_blocks, seen, count + 1)
        end
    end

    def part1(blocks) do
        {count, _loop} = run(blocks, Map.new(), 0)
        count
    end

    def part2(blocks) do
        {_count, loop} = run(blocks, Map.new(), 0)
        loop
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
