input = IO.read(:stdio, :eof)

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\n")
        |> Enum.reduce(Map.new(), fn (line, programs) ->
            [left, right] = String.split(line, " <-> ")
            Map.put(
                programs,
                String.to_integer(left),
                right |> String.split(", ") |> Enum.map(&String.to_integer/1)
            )
        end)
    end

    defp traverse(item, visited, connections) do
        Map.get(connections, item)
        |> Enum.reduce(visited, fn (conn, acc) ->
            if not MapSet.member?(acc, conn) do
                traverse(conn, MapSet.put(acc, conn), connections)
            else
                acc
            end
        end)
    end

    defp traverse(item, connections) do
        traverse(item, MapSet.new([item]), connections)
    end

    def part1(input) do
        MapSet.size(traverse(0, input))
    end

    def part2(input) do
        {_all_visited, groups} =
            input
            |> Map.keys()
            |> Enum.reduce({MapSet.new(), MapSet.new()}, fn (item, {all_visited, groups}) ->
                if MapSet.member?(all_visited, item) do
                    {all_visited, groups}
                else
                    group = traverse(item, input)
                    {MapSet.union(all_visited, group), MapSet.put(groups, group)}
                end
            end)
        MapSet.size(groups)
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
