package main

import "fmt"

func main() {

	var a float64

	fmt.Scan(&a)

	t := a * a * 3.14159

	fmt.Printf("A=%.4f\n", t)

}
