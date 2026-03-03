// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaz:msg/Ej2Mensaje.idl
// generated code does not contain a copyright notice

#ifndef INTERFAZ__MSG__DETAIL__EJ2_MENSAJE__STRUCT_H_
#define INTERFAZ__MSG__DETAIL__EJ2_MENSAJE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'posicion'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'fecha'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/Ej2Mensaje in the package interfaz.
typedef struct interfaz__msg__Ej2Mensaje
{
  int32_t numero;
  geometry_msgs__msg__Pose posicion;
  rosidl_runtime_c__String fecha;
} interfaz__msg__Ej2Mensaje;

// Struct for a sequence of interfaz__msg__Ej2Mensaje.
typedef struct interfaz__msg__Ej2Mensaje__Sequence
{
  interfaz__msg__Ej2Mensaje * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaz__msg__Ej2Mensaje__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFAZ__MSG__DETAIL__EJ2_MENSAJE__STRUCT_H_
