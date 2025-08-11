fun main() {
    val t = readLine()!!.toInt()
    repeat(t) {
        val (n, k) = readLine()!!.split(" ").map { it.toInt() }

        if (k < 1 || k > n) {
            println(-1)
            return@repeat
        }

        val m = 1
        val leftBorders = mutableListOf<Int>()

        leftBorders.add(k)

        println(m)
        println(leftBorders.joinToString(" "))
    }
}
